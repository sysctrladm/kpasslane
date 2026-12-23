# v1.0.20

- Increase the approved unlock-and-export symbol stroke from 6 to 9 units (+50%), retaining its centerline geometry, placement and existing macOS icon silhouette.

# v1.0.18

- Preserve the approved Option A symbol; use the Portlane outer silhouette for the macOS icon and generate the ICNS with native Apple tools. Verify the bundled icon in the final DMG. This targets macOS legacy icon wrapping; Finder rendering still requires visual validation.

# v1.0.16

- Refine the monochrome unlock-and-export icon: reduce the symbol by 15%, center it and align the outer tile with Soundlane and Mailane. Update SVG, PNG and ICNS artwork together.
- Trigger automatic release workflows only on version tags; retain Linux pull-request checks and manual preview builds.

# v1.0.14

- Use adaptive monochrome primary actions and status symbols in the export interface. Follow macOS light and dark appearance; system file dialogs retain native styling.

# v1.0.12

- Adopt the RootPrompt macOS bundle identifier `ir.rootprompt.kpasslane` for application metadata, signing and DMG verification.
- Fix Apple `lipo` argument order when verifying thin and universal binaries; add Linux preflight regression tests.

# v1.0.10

- Run routine checks on Linux and reserve a single macOS runner for tagged releases and manual preview builds.
- Cross-compile both slices; preserve native regression, parity and DMG checks.
- Group weekly GitHub Actions dependency updates and cancel superseded development runs.

# v1.0.8

Rebrand as KPasslane; universal DMG and Portlane-style installer.

# Changelog

## 1.0.4 — KeePassXC-style CSV compatibility (native CI pending)

- Default KeePassXC Compatible CSV: canonical ten-column layout with occupied group paths.
- Retain the extended CSV and all existing formats and security hardening.
- Add reference, Rust and encrypted fixture parity tests; update release instructions.
- Based on the supplied v1.0.2 archive, not a verified v1.0.3 checkout.

## 1.0.2 — hardening (source candidate; native CI pending)

- Escape ambiguous Bitwarden folder names and disambiguate duplicate siblings by UUID.
- Map notes-only entries to secure notes in Bitwarden JSON; retain unmapped raw OTP fields.
- Stage and atomically publish output without overwriting files; clean up on normal errors.
- Index entries by UUID, avoid full group-tree metadata clones and skip entry hydration for Groups CSV.
- Wipe extracted rows and attachments on drop; provide safe error categories.
- Derive release version from Cargo.toml, verify tag and lockfile, pin action SHAs and enable PR builds.
- Add synthetic and native regression cases; actual macOS builds and destination imports remain unverified.

## 1.0.1 — group-export fix (pending CI validation)

- Export every group independently of login entries via Groups CSV and Complete ZIP groups.csv.
- Add Bitwarden JSON with explicit folder IDs and active login-to-folder associations.
- Preserve empty and nested groups; retain root and recycled groups in the full inventory.
- Show group counts on the result screen and clarify destination limitations.
- Add regression cases for empty folders, duplicate names under different parents, nesting and groups-only databases.
- Existing CSV layouts remain unchanged; no fake login entries.

## 1.0.0 — initial native release

- Native SwiftUI interface, file chooser, drag-and-drop and optional key file.
- Dedicated progress, success and failure screens; no redundant toolbar open button.
- Original blue lock and download icon.
- Replace Python runtime with statically linked Rust keepass-rs engine.
- Seven export modes and synthetic parity tests against the previous engine.
- Separate compressed ARM64 and x86_64 DMGs and automated release checksums.
- Bundle identifier `sysctrladm.kdbx.exporter`.

- Fix protected-field decryption order, including password history and protected OTP fields.
- Adapt the patch to the quick-xml 0.42 string API.
- Extend encrypted synthetic regression tests and safe diagnostic reporting.

Manual CI build #4 passed on both architectures. Commit the tested dependency lockfile and verify the locked build and local application before publishing.
