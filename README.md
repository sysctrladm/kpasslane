<p align="center"><img src="AppIcon.png" alt="KPasslane application icon" width="96" height="96"></p>
<h1 align="center">KPasslane</h1>
<p align="center"><strong>Your vault. Your data.</strong></p>
<p align="center">Native, offline KeePass database export for macOS.</p>
<p align="center"><a href="https://github.com/sysctrladm/kpasslane/releases/latest"><img src="https://img.shields.io/github/v/release/sysctrladm/kpasslane?label=release" alt="Latest release"></a> <img src="https://img.shields.io/badge/macOS-15%2B-555555" alt="macOS 15+"> <img src="https://img.shields.io/badge/architecture-Apple%20Silicon%20%7C%20Intel-555555" alt="Universal"></p>
<p align="center"><a href="https://github.com/sysctrladm/kpasslane/releases/latest"><strong>Download for macOS</strong></a> · <a href="https://github.com/sysctrladm/kpasslane/issues">Report an issue</a> · <a href="SECURITY.md">Security</a></p>

---

KPasslane exports your own KeePass database locally using SwiftUI and a statically linked Rust engine. No account, telemetry or additional runtime is required.

## Installation

Download the universal DMG, open it and drag KPasslane into Applications. Requires macOS 15 or later. Builds are ad-hoc signed, not notarized; do not disable Gatekeeper globally. Only open trusted builds.

## Usage

Choose your KDBX file, enter its password and optional key file, select a format and export destination. Existing exports can be replaced only with explicit authorization. Exports are plaintext.

## Export formats

| Format | Contents |
|---|---|
| KeePassXC Compatible CSV (default) | Ten standard columns, active entries and occupied nested group paths |
| Universal CSV (Extended) | Active entries, standard fields, raw custom fields, OTP, group paths and entry metadata |
| Apple Passwords | Standard login fields and supported TOTP URI |
| Bitwarden JSON (with folders) | Active logins and notes-only items, custom fields, supported TOTP and explicit folder records, including empty and nested groups |
| Bitwarden CSV | Login CSV, occupied group paths, custom text fields and supported TOTP URI |
| Groups CSV | All group names, paths, UUIDs, parent UUIDs and recycle status; no password entries |
| 1Password | CSV intended for manual column mapping |
| Complete archive | Active CSV, all-entry CSV including historical/recycled versions, decoded XML, groups.json, groups.csv, attachments and manifest |
| JSON | Structured rows, full group hierarchy, XML and base64 binary content |
| KeePass XML | Decoded XML; referenced KDBX4 binaries are separate in archive/JSON |

### Preserving groups

Choose **Complete archive** for the full hierarchy (including root, empty and recycled groups), `groups.csv` for a readable inventory and `groups.json` for group metadata. The standalone **Groups CSV** mode produces the same inventory without password entry rows. The `group_path_json` field preserves names containing slashes without ambiguity; UUID and parent UUID identify groups independently of names.

For Bitwarden individual-vault migration, choose **Bitwarden JSON (with folders)** and select Bitwarden (json) in the destination importer. This emits explicit folder IDs and associates active items by group UUID, preserving empty folder records and excluding recycled groups and historical entries. The database root is included as a folder, matching the previous CSV path convention. Bitwarden represents nesting using slash-delimited names. Both Bitwarden formats escape literal `%`, `/`, and `~` as `%25`, `%2F`, and `%7E`; empty segments become `%00`; duplicate sibling names receive a `~` plus their UUID. This changes ambiguous display names deliberately, not the original database. JSON classifies notes-only entries as secure notes; other entries remain logins with custom fields, rather than guessing credit-card or identity schemas. The complete archive retains the original structure. Verify empty-folder import behavior in a test vault before migration; destination behavior is not guaranteed. This format does not carry attachments or complete KeePass metadata. See [Bitwarden custom import format](https://bitwarden.com/help/condition-bitwarden-import/).

KeePassXC Compatible CSV is the recommended first choice when your destination already accepts KeePassXC CSV. It uses Group, Title, Username, Password, URL, Notes, TOTP, Icon, Last Modified and Created in that order, UTF-8, quoted fields, LF line endings and root-inclusive slash-separated paths. Dates use the extracted KDBX timestamp representation (normally UTC ISO 8601). It does not resolve entry references or promise byte-for-byte parity with KeePassXC. Empty groups cannot be represented without fake entries. Literal slashes and duplicate group names can remain ambiguous in CSV. Select the KeePassXC importer in the destination and test with a synthetic vault. Universal CSV (Extended) and Bitwarden CSV retain paths only for entries that exist. Apple Passwords and the existing 1Password CSV do not carry KeePass groups. No fake login records are generated for empty groups.

Known KeePass OTP fields are normalized to `otpauth://` URIs where possible; original fields are kept. Unknown plugin formats are not interpreted. The complete archive is intended for data preservation, not guaranteed lossless re-import. The engine rejects unknown protected XML fields, unmatched entries or attachment mappings rather than silently exporting incorrect data. Unreferenced attachment bytes may receive generated names. KDBX3 attachment protection variants and nonstandard plugin features require further compatibility testing. Permanently deleted data, hardware secrets and external files cannot be recovered. Keep the original encrypted database.

## Security

All conversion is local. The application has no intentional network requests, analytics or password storage. Exports are **unencrypted** and may contain passwords, OTP seeds, historical data and recovery codes. Output is staged in a private (0700) directory with a 0600 file and published atomically, replacing an existing regular file only with explicit authorization. Use a trusted local filesystem supporting hard links (e.g. APFS); unsupported destinations fail closed. A forced termination can leave plaintext in a hidden `.kdbx-export-*` staging directory; remove it after confirming no export is running. Do not open CSVs in spreadsheet software. See [SECURITY.md](SECURITY.md).

## Build and release

GitHub Actions runs Linux checks for pushes and pull requests. Release tags and manual builds use one Apple Silicon macOS runner to cross-compile both slices, test the final universal app natively (and through Rosetta if available), sign it and verify the DMG. Intel native runtime testing is not guaranteed. See [BUILD-INSTRUCTIONS.md](BUILD-INSTRUCTIONS.md).

## License

MIT. See [THIRD-PARTY.md](THIRD-PARTY.md) for dependency notices.
