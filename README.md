<p align="center">
  <img src="AppIcon.png" alt="KPasslane application icon" width="96" height="96">
</p>

<h1 align="center">KPasslane</h1>
<p align="center"><strong>Your vault. Your data.</strong></p>
<p align="center">A native macOS utility for exporting KeePass databases.</p>
<p align="center">
  <a href="https://github.com/sysctrladm/kpasslane/releases/latest"><img src="https://img.shields.io/github/v/release/sysctrladm/kpasslane?label=release" alt="Latest release"></a>
  <img src="https://img.shields.io/badge/macOS-15%2B-555555" alt="macOS 15 or later">
  <img src="https://img.shields.io/badge/architecture-Apple%20Silicon%20%7C%20Intel-555555" alt="Apple Silicon and Intel">
</p>
<p align="center">
  <a href="https://github.com/sysctrladm/kpasslane/releases/latest"><strong>Download for macOS</strong></a> ·
  <a href="https://github.com/sysctrladm/kpasslane/issues">Report an issue</a> ·
  <a href="https://rootprompt.ir">Website</a>
</p>

---

KPasslane helps you move your credentials between password managers or preserve the contents of a KeePass database for your own records. Open a local `.kdbx` file, unlock it with your existing credentials and choose an export format. Your original encrypted database remains unchanged.

Built with SwiftUI and a statically linked Rust engine based on [keepass-rs](https://github.com/sseemayer/keepass-rs). No mandatory account, telemetry, AI features or external runtime packages. Database processing takes place locally on your Mac.

## Features

| Feature | Description |
| --- | --- |
| Native macOS interface | File selection and drag-and-drop, export progress, results and Reveal in Finder via **Show in Finder**. |
| KeePass database access | Password, optional key file or key-file-only access to supported KDBX databases. |
| Password migration | KeePassXC-compatible CSV, Apple Passwords, Bitwarden and 1Password-oriented export options. |
| Group preservation | Full group inventory, nested paths and explicit Bitwarden folder records, including empty folders. |
| Complete export | ZIP and JSON options for preserving entries, historical data, groups and supported attachment content. |
| OTP support | Converts recognized KeePass OTP fields to standard `otpauth://` URIs where possible. |
| Safe file replacement | Explicitly authorized atomic replacement of existing regular export files. Failed exports before publication leave the previous file intact. |
| Offline operation | No intentional network access, analytics or credential storage. |
| Universal application | One macOS DMG for Apple Silicon and Intel. |

## Download and install

1. Download **`KPasslane-v<version>-universal.dmg`** from the [latest GitHub release](https://github.com/sysctrladm/kpasslane/releases/latest).
2. Open the disk image and drag KPasslane into Applications.
3. Launch KPasslane from Applications.

**Requirements:** macOS 15 Sequoia or later, on Apple Silicon or Intel. No Xcode, Rust, Cargo, Homebrew, Python or additional runtime packages are required for normal use.

> KPasslane builds are ad-hoc signed, not notarized. macOS may require approval in Privacy & Security before opening a trusted build. Do not disable Gatekeeper globally. Quit the old version before installing an update. Verify exports with a synthetic database before relying on a new release for important migrations.

## Getting started

- **Open a database:** Click **Choose Database…** or drag a `.kdbx` file onto the application.
- **Unlock:** Enter the database password and, if required, choose its key file. Enable **Use key file only** for a database that uses no password.
- **Choose a format:** Select the destination format from **Export as**. Use KeePassXC Compatible CSV for compatible importers, Bitwarden JSON for explicit folders or Complete archive for preservation.
- **Export:** Click **Export…**, review the plaintext warning and select a private local destination. Confirm replacement explicitly if the destination already exists.
- **Verify:** On success, use **Show in Finder** to locate the output. Import it into the destination password manager and verify entries, folders, OTP and attachments as applicable. Keep the original encrypted database and remove plaintext exports after migration.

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

## Privacy and security

- The original encrypted database is opened read-only. Conversion is local, with no intentional telemetry, network requests or password storage.
- **All exports are plaintext, including ZIP archives.** They can contain passwords, OTP seeds, recovery codes, attachments and, depending on format, historical or recycled entries. Save them to a private, non-synced location.
- Output is staged in a private directory (`0700`) with a file restricted to the current user (`0600`). New files are published using an exclusive hard link; explicitly approved replacements use atomic rename after the output is synced. Symbolic links and aliases of the source database or key file are rejected as replacement targets.
- Use a trusted local filesystem supporting hard links (for example, APFS). Unsupported destinations fail closed. Do not export into a directory untrusted users can modify.
- A crash or forced termination can leave plaintext in a hidden `.kdbx-export-*` staging directory. Remove it after confirming that the application is not running. Deleting plaintext files does not guarantee erasure from SSDs or backups.
- The UI clears the password after attempts, and the engine wipes extracted values and binary buffers on normal drop. This does not guarantee complete memory zeroization or protect against a compromised session.
- Only open trusted KDBX databases. Hostile files can exhaust memory or processing resources. Do not open exported CSV files in spreadsheet applications; cell values may be interpreted as formulas.

KPasslane is not independently security audited. Keep the original encrypted database, verify migrations and consult [Security](SECURITY.md) for limitations and private vulnerability reporting.

## Build from source

The recommended build environment is GitHub Actions. No additional software needs to be installed on your Mac to trigger a build or publish a release.

```bash
git clone https://github.com/sysctrladm/kpasslane.git
cd kpasslane
```

Open [GitHub Actions](https://github.com/sysctrladm/kpasslane/actions), select **Validate and release KPasslane** and choose **Run workflow** to build a preview without publishing a release. This runs Linux validation first, then uses a single Apple Silicon macOS runner to cross-compile both architectures and package a universal DMG.

The CI builder produces `dist/KPasslane.app` and `dist/KPasslane-Universal.dmg` before naming the uploaded DMG `KPasslane-v<version>-universal.dmg`. Download the DMG from the workflow's `universal-dmg` artifact. The native application does not depend on Python or Rust tooling at runtime.

For developers, the [build and release instructions](BUILD-INSTRUCTIONS.md) describe dependency preparation, version consistency and the automated release process. The [validation notes](VALIDATION.md) provide additional testing context.

## Releases and validation

Pull requests run Linux source and Rust engine checks. A plain push to `main` does not start a workflow. Matching even-numbered patch tags (for example, `v1.0.16`, `v1.0.18`) trigger one release workflow with Linux validation followed by the universal macOS build. The workflow compiles both architecture slices, signs the application, runs synthetic export parity tests and verifies the packaged DMG before publishing it. Only the universal DMG is attached as a release asset; GitHub also generates its own source archives.

The Intel slice is runtime-tested under Rosetta when available. Otherwise, it is cross-compiled and architecture-verified. Native Intel hardware, GUI behavior, Finder mounting and destination password-manager import behavior still require manual validation. See [GitHub Releases](https://github.com/sysctrladm/kpasslane/releases) for available downloads.

## Feedback and support

Found a bug or have an idea? [Open an issue](https://github.com/sysctrladm/kpasslane/issues) with your KPasslane version, macOS version, Mac architecture, export format, relevant steps and expected behavior. Include a sanitized error message or a synthetic test database if helpful.

Do not include real databases, passwords, key files, OTP seeds, personal information or plaintext exports. Report potential vulnerabilities privately through GitHub Security → Report a vulnerability if enabled; see [Security](SECURITY.md).

See the [development history](CHANGELOG.md) for implementation notes and [GitHub Releases](https://github.com/sysctrladm/kpasslane/releases) for version history and downloads.

## Acknowledgments

- [keepass-rs](https://github.com/sseemayer/keepass-rs) — native KeePass database parsing and decryption; a project-local patch preserves protected-field document order.
- [PyKeePass](https://github.com/libkeepass/pykeepass) — synthetic reference fixtures and parity tests, used only during development and CI; not distributed with the application.
- [Rust](https://www.rust-lang.org/) and the Rust crate ecosystem — serialization, XML, CSV, ZIP and other export functionality.
- [SwiftUI](https://developer.apple.com/xcode/swiftui/) — native macOS user interface.

Third-party license notices are included with the application. See [Third-party components](THIRD-PARTY.md) for details.

## License

KPasslane is distributed under the [MIT License](LICENSE). Third-party dependencies retain their respective licenses.

---

<p align="center">Developed by <strong>Mohammad Naeim</strong> · <a href="https://rootprompt.ir">RootPrompt</a><br>© 2026 RootPrompt</p>

Release input policy: [Build and release](BUILD-INSTRUCTIONS.md) · [Security](SECURITY.md).
