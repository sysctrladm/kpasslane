# Build and release

No local Rust, Python packages, Xcode or GitHub CLI installation is needed.

- Open or update a pull request: Linux checks the committed version and lockfile, prepares dependencies, runs Rust tests and Python group regression tests. No macOS runner is requested.
- Optional preview: choose **Run workflow** on the Actions page and select `main`. After Linux checks, one Apple Silicon macOS runner cross-compiles both Rust/Swift slices, signs and parity-tests the universal application and produces a verified DMG artifact. Manual runs do not publish releases.
- A plain push to `main` does not start a workflow. For a release, push your commit to `main`, then push an unused even patch tag matching `Cargo.toml`, `Cargo.lock` and `version.py`. The workflow runs Linux checks, then the universal macOS build and DMG verification, then an Ubuntu publishing job. Only the DMG is attached to the release. GitHub adds its own source archives.

For subsequent releases update all three version files together; increment the patch by two. A version-only change can update the root package entry in the lockfile without installing Cargo locally. Dependency changes require a Cargo-generated lockfile. CI uses `--locked` and rejects lockfile modifications. Do not move published or existing tags to a different commit; use a new even patch number.

The macOS runner executes the final app's synthetic export parity tests natively, and runs them again through Rosetta if available. If Rosetta is unavailable the Intel slice is compiled, linked and architecture-verified but not executed; native Intel validation requires an Intel Mac. No security or output regression tests have been removed. The app uses the bundle identifier `ir.rootprompt.kpasslane`; the internal Rust crate name is unchanged. macOS may treat this as a new application identity, so previous per-app preferences or permissions may not carry over. Finder bounds are centered for a reference 1440 × 900 desktop, not dynamically centered on every display.

The approved brand artwork remains `AppIcon.svg` and `AppIcon.png`. The platform-specific `AppIcon-macOS.png` preserves the glyph and uses Portlane’s outer silhouette; the CI builder generates all standard ICNS sizes with `sips` and `iconutil`. Verify Finder and Dock appearance on macOS 26 separately from binary and DMG checks.
