# Mobile review checks

- **Artifact and secrets.** Inspect debug menus, endpoints, manifests and entitlements, shipping test accounts, backup policy, signing, and bundled configuration. Treat client-side environment variables as readable. Redact logs and keep signing and store credentials isolated from pull-request jobs.
- **Account and network.** Trace authorization to the server for sensitive operations. Review session expiry, link and push input handling, HTTPS settings, offline caches, and account deletion. Evaluate backend and client responsibilities separately.
- **Storage and diagnostics.** Trace platform key storage, retention, export, restore, deletion, and telemetry. Inspect a sanitized test event where supported and verify its destination. Check migrations against representative prior data.
- **Dependencies.** Use lockfiles and approved build inputs. Inspect native plugins and SDK permissions, data collection, published advisories, and build scripts in the affected path. Verify downloaded assets against a trusted expected checksum or signature where available.
- **Games.** Review server ownership of purchases or competitive state, platform purchase verification, account boundaries, anti-abuse controls for chat and user-generated content, and privacy effects of ads or analytics. Review only shipped capabilities.

Use [OWASP MASVS](https://mas.owasp.org/MASVS/) to map coverage for a broader audit. Use current Apple and Google documentation when a review depends on live store requirements.
