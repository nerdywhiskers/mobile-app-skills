---
name: review-mobile-security
description: Review mobile app or game code, configuration, data flows, or release artifacts for security and privacy risks. Use for a targeted defensive audit, sensitive capability review, or pre-release hardening.
---

# Review mobile security

1. Establish the requested boundary and release variant. Identify the data, privileged operations, external services and SDKs, and inputs that cross trust boundaries. Trace where data is collected, stored, backed up, logged, transmitted, exported, and deleted. Compare actual behavior to the brief’s promises about offline use, sharing, retention and deletion. During design, identify decisions that need resolution before collecting real data. Label design assumptions separately from verified behavior.
2. Inspect the relevant source and resolved configuration. Examine a release-shaped artifact when the risk involves build-time flags, bundled values, signing, permissions, or SDK behavior. Use local fixtures and approved test data. Consult [mobile review checks](references/review-checks.md) for only the applicable surfaces.
3. Verify defensively with source inspection, artifact inspection, existing tests, or benign checks in an authorized test environment. Keep secret values, private data, and raw diagnostic payloads out of the report. If a credential appears exposed, cite its location and type, and report the required containment without repeating the credential.
4. Report each finding with severity, affected code or artifact, evidence, consequence, and an actionable fix or acceptance check. Mark hypotheses and unavailable evidence explicitly. If hardening is in scope, make focused fixes and rerun the relevant checks.
