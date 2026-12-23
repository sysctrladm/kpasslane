# KPasslane v1.0.20

- Increase the approved unlock-and-export symbol stroke from 6 to 9 units (+50%), retaining its centerline geometry, placement and existing macOS icon silhouette.

- Preserve the approved monochrome symbol and use Portlane-style native icon packaging to address macOS icon wrapping.

- Refined black-and-white icon with a 15% smaller, centered symbol and matched outer tile.
- One automatic workflow per release tag; pull requests retain Linux validation and manual preview builds remain available.

- Adaptive black-and-white export interface with high-contrast primary actions and monochrome success and error symbols. Native system dialogs retain their own styling.

- New macOS bundle identifier `ir.rootprompt.kpasslane`; previous app-specific preferences or permissions may not carry over.
- Fix Apple `lipo` argument order when verifying thin and universal binaries; add Linux preflight regression tests.

- New monochrome unlock-and-export identity and Portlane-style Finder installer (from v1.0.8).
- Universal Intel and Apple Silicon DMG.
- Streamlined release pipeline using one macOS runner, with Linux preflight checks.
- Existing export and security behavior retained.
- Intel runtime validation requires Rosetta or a separate Intel Mac test.
