"""Portable regression tests for the macOS lipo invocation contract."""
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from build_macos import verify_arch, build_app_icon


class LipoVerificationTests(unittest.TestCase):
    @patch('build_macos.subprocess.run')
    def test_thin_binaries(self, run):
        for arch in ('arm64', 'x86_64'):
            with self.subTest(arch=arch):
                binary = Path('build/slices') / arch
                verify_arch(binary, arch)
                run.assert_called_with(['lipo', str(binary), '-verify_arch', arch], check=True)

    @patch('build_macos.subprocess.run')
    def test_universal_binary(self, run):
        binary = Path('dist/KPasslane.app/Contents/MacOS/KPasslane')
        verify_arch(binary, 'arm64', 'x86_64')
        run.assert_called_once_with(
            ['lipo', str(binary), '-verify_arch', 'arm64', 'x86_64'], check=True)

    @patch('build_macos.subprocess.run', side_effect=subprocess.CalledProcessError(1, 'lipo'))
    def test_architecture_failure_stops_build(self, run):
        with self.assertRaises(subprocess.CalledProcessError):
            verify_arch(Path('build/slices/arm64'), 'arm64')


class IconBuildTests(unittest.TestCase):
    @patch('build_macos.run')
    def test_native_icon_sizes_and_output(self, run):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            resources = root / 'Resources'
            resources.mkdir()
            iconset = root / 'AppIcon.iconset'
            source = root / 'AppIcon-macOS.png'
            destination = resources / 'AppIcon.icns'
            def fake(*args):
                if args[0] == 'iconutil':
                    destination.write_bytes(b'icns')
            run.side_effect = fake
            build_app_icon(source, resources, iconset)
            self.assertEqual(run.call_count, 11)
            for size in (16, 32, 128, 256, 512):
                for scale in (1, 2):
                    suffix = '@2x' if scale == 2 else ''
                    run.assert_any_call('sips', '-z', size*scale, size*scale, source, '--out', iconset / f'icon_{size}x{size}{suffix}.png')
            run.assert_called_with('iconutil', '-c', 'icns', iconset, '-o', destination)

    @patch('build_macos.run')
    def test_missing_icon_fails_build(self, run):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with self.assertRaises(RuntimeError):
                build_app_icon(root / 'source.png', root, root / 'iconset')


if __name__ == '__main__':
    unittest.main()
