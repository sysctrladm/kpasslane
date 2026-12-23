"""Portable regression tests for the macOS lipo invocation contract."""
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

from build_macos import verify_arch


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


if __name__ == '__main__':
    unittest.main()
