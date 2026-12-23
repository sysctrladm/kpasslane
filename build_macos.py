"""CI-only builder. The DMG contains a single Swift/Rust executable, not Python."""
import json, os, pathlib, plistlib, shutil, subprocess, sys, re
P=pathlib.Path

def run(*args): subprocess.run([str(a) for a in args],check=True)

def verify_arch(binary, *architectures):
    # Apple's lipo consumes every argument after -verify_arch as an architecture.
    # The input path must therefore precede the option, including for fat binaries.
    run('lipo', binary, '-verify_arch', *architectures)


def build_app_icon(source, resources, iconset):
    # Match Portlane's native macOS icon generation pipeline.
    if iconset.exists():
        shutil.rmtree(iconset)
    iconset.mkdir(parents=True)
    for size in (16, 32, 128, 256, 512):
        for scale in (1, 2):
            suffix = '@2x' if scale == 2 else ''
            output = iconset / f'icon_{size}x{size}{suffix}.png'
            run('sips', '-z', size * scale, size * scale, source, '--out', output)
    destination = resources / 'AppIcon.icns'
    run('iconutil', '-c', 'icns', iconset, '-o', destination)
    if not destination.is_file() or not destination.stat().st_size:
        raise RuntimeError('Missing or empty macOS application icon')


def main():
    version = sys.argv[1]
    if not re.fullmatch(r'\d+\.\d+\.\d+', version):
        raise SystemExit('Invalid application version')
    if sys.platform != 'darwin' or subprocess.check_output(['uname','-m'],text=True).strip() != 'arm64':
        raise SystemExit('Universal CI builder requires an Apple Silicon macOS runner')
    os.environ['MACOSX_DEPLOYMENT_TARGET'] = '15.0'
    sdk = subprocess.check_output(['xcrun','--sdk','macosx','--show-sdk-path'],text=True).strip()
    os.environ['SDKROOT'] = sdk
    app = P('dist/KPasslane.app')
    resources = app/'Contents/Resources'
    executable = app/'Contents/MacOS/KPasslane'
    resources.mkdir(parents=True,exist_ok=True)
    executable.parent.mkdir(parents=True,exist_ok=True)
    slices = P('build/slices')
    slices.mkdir(parents=True,exist_ok=True)
    # Link the Rust static library into the matching Swift Mach-O slice.
    # Neither an Intel runner nor a second app bundle is required.
    for arch, target in [('arm64','aarch64-apple-darwin'), ('x86_64','x86_64-apple-darwin')]:
        run('cargo','build','--release','--locked','--target',target)
        lib = P('target')/target/'release/libkdbx_exporter_engine.a'
        binary = slices/arch
        run('xcrun','swiftc','-swift-version','5','-sdk',sdk,'-target',f'{arch}-apple-macos15.0','-O','-whole-module-optimization','-import-objc-header','bridge.h','main.swift',lib,'-framework','Security','-framework','CoreFoundation','-liconv','-lresolv','-o',binary)
        run('strip','-S',binary)
        verify_arch(binary, arch)
    run('lipo','-create',slices/'arm64',slices/'x86_64','-output',executable)
    executable.chmod(0o755)
    verify_arch(executable, 'arm64', 'x86_64')
    build_app_icon(P('AppIcon-macOS.png'), resources, P('build/AppIcon.iconset'))
    plist=dict(CFBundleIdentifier='ir.rootprompt.kpasslane',CFBundleName='KPasslane',CFBundleDisplayName='KPasslane',CFBundleExecutable='KPasslane',CFBundlePackageType='APPL',CFBundleInfoDictionaryVersion='6.0',CFBundleShortVersionString=version,CFBundleVersion=version,CFBundleIconFile='AppIcon',LSApplicationCategoryType='public.app-category.utilities',LSMinimumSystemVersion='15.0',NSHighResolutionCapable=True,NSHumanReadableCopyright='Copyright © 2026 sysctrladm')
    with (app/'Contents/Info.plist').open('wb') as f: plistlib.dump(plist,f)
    # Retain third-party notices from downloaded Rust crates (no Python packages in bundle).
    meta=json.loads(subprocess.check_output(['cargo','metadata','--locked','--format-version','1'],text=True)); notices=resources/'Third-party notices';notices.mkdir(exist_ok=True)
    for pkg in meta['packages']:
        if pkg['source'] is None and pkg['name'] != 'keepass': continue
        folder=notices/(pkg['name']+'-'+pkg['version']);folder.mkdir(exist_ok=True)
        (folder/'metadata.txt').write_text(f"{pkg['name']} {pkg['version']}\nLicense: {pkg['license']}\nRepository: {pkg['repository']}\n",encoding='utf-8')
        for candidate in P(pkg['manifest_path']).parent.iterdir():
            if candidate.is_file() and candidate.name.lower().startswith(('license','licence','copying','notice','copyright','unlicense')):shutil.copy(candidate,folder/candidate.name)
    shutil.copy('LICENSE',resources/'LICENSE.txt');shutil.copy('SECURITY.md',resources/'Security.txt')
    run('codesign','--force','--sign','-','--identifier','ir.rootprompt.kpasslane',app);run('codesign','--verify','--deep','--strict',app)
    run('file',executable);run('otool','-L',executable)
    # Test the final universal binary, not a separate development build.
    run(sys.executable,'test_parity.py',executable)
    # Some hosted ARM macOS images provide Rosetta. If available, require the
    # same parity tests through the Intel slice. Otherwise report the limitation;
    # successful cross-compilation is not native Intel runtime validation.
    if subprocess.run(['/usr/bin/arch','-x86_64','/usr/bin/true'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode == 0:
        import shlex
        wrapper = slices/'run-intel'
        wrapper.write_text('#!/bin/sh\nexec /usr/bin/arch -x86_64 ' + shlex.quote(str(executable.resolve())) + ' "$@"\n')
        wrapper.chmod(0o700)
        run(sys.executable,'test_parity.py',wrapper)
        print('Intel slice parity passed under Rosetta (not native Intel hardware).')
    else:
        print('::warning::Rosetta unavailable; Intel slice was compiled and verified but not runtime-tested. Test on an Intel Mac before relying on Intel compatibility.',flush=True)


if __name__ == '__main__':
    main()
