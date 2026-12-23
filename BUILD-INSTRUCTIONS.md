# Build and release

No local Rust, Python packages or Xcode installation is needed. Push main to trigger CI. After successful checks, push an even patch tag matching Cargo.toml, Cargo.lock and version.py. The release job publishes only the universal DMG. The existing bundle identifier and internal Rust crate name are retained for compatibility. Finder bounds are centered for a reference 1440 × 900 desktop, not dynamically centered on every display.

For subsequent releases update all three version files together; increment the patch by two. CI validates the committed lockfile.
