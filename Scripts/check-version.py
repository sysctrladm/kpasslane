"""Fail closed if a release version or committed lockfile is inconsistent."""
import os
import re
import runpy
import tomllib
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with (root / 'Cargo.toml').open('rb') as f:
    package = tomllib.load(f)['package']
version = package['version']
if not re.fullmatch(r'(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)', version):
    raise SystemExit('Expected a stable major.minor.patch version')
if int(version.split('.')[-1]) % 2:
    raise SystemExit('Even patch versions only')
if runpy.run_path(str(root / 'version.py'))['VERSION'] != version:
    raise SystemExit('version.py must match Cargo.toml')
with (root / 'Cargo.lock').open('rb') as f:
    packages = tomllib.load(f)['package']
locked = [p for p in packages if p['name'] == package['name'] and 'source' not in p]
if len(locked) != 1 or locked[0]['version'] != version:
    raise SystemExit('Committed Cargo.lock must match Cargo.toml')
if os.environ.get('GITHUB_REF_TYPE') == 'tag' and os.environ.get('GITHUB_REF_NAME') != 'v' + version:
    raise SystemExit('Tag must match package version')
print(version)
