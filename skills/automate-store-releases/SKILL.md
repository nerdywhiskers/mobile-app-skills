---
name: automate-store-releases
description: Set up or extend agent automation that builds, uploads, rolls out, and monitors mobile releases on Google Play or Apple App Store Connect. Use when the user wants an agent or CI to manage releases instead of manual store uploads.
---

# Automate store releases

1. Resolve the requested operations and audience. Setup alone covers local configuration and offline tests. Keep live triggers disabled until authorized. Creating accounts, granting access, changing secrets, contacting a provider for validation, uploading, distributing, submitting for review and releasing each need coverage in the request or an existing approved policy. Reuse that authorization within scope.
2. Inspect trusted CI, Fastfiles, build profiles, existing uploaders and secret references without reading credentials. Check remote state where authorized. Identify missing owner steps, signing requirements and actual grants. Consult the relevant [Play](references/google-play-automation.md) or [Apple](references/ios-appstore-automation.md) guide. Verify current provider requirements for the target account before implementing.
3. Reuse existing tooling. Separate build, transfer, distribution, review and rollout jobs. Bind each to the exact signed artifact or provider build ID, account, app, operation and destination. Check for automatic distribution and implicit defaults. Stop on mismatches or unresolved scope. Restrict privileged jobs to trusted code and least-privilege credentials.
4. Exercise setup against a fake provider with synthetic data. Assert no live calls. Test a mismatched destination, a timeout after acceptance and missing health data. For authorized live work, check existing state first, perform only the resolved action and read back the exact result. After a timeout reconcile by request ID and exact build. Retry only on evidence of failure or nonacceptance. Report pending when inconclusive.
5. For ongoing automation record the allowed tracks or groups, promotion thresholds, minimum sample, observation window, hold and recovery rules and alert destination. Hold on missing or stale evidence. Act only within policy. Report simulated results separately from provider receipts, actual audience, remaining owner steps and recovery limits.
