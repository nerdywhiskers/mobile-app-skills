# Mobile App Skills implementation plan

December 1, 2026 · Proposed

## Goal

Make the first mobile build easy to start and the tenth release easy to repeat. Give an agent a short path from a product brief to an installable core flow, a way to keep architecture and dependencies maintainable, and evidence it can use to verify security, device behavior, and store delivery. Support both new projects and incremental adoption in existing apps.

## Scope and decisions

- Start with Expo/React Native as the reference starter and Unity as the first game integration. The QA, security, review, and release contracts apply to either. Other engines can use the artifact upload path after producing a correctly signed build. Add engine-specific starters only after a real project needs one.
- Use the app’s existing framework, navigation, package manager, tests, and CI when adopting the skills. Apply the starter only to new projects or explicitly requested scaffolding. Keep platforms scoped to those the project is targeting, with a real installation route for each.
- Keep application behavior and store destinations under project control. Share skill instructions and a few deterministic checks. Defer a full game template, backend framework, fleet dashboard, policy engine, and cross-provider deployment service.
- Store upload, beta distribution, review submission, and public release are distinct operations. Automate repetitive steps using the project’s authorized destination and preserve a console path for first-time setup, exceptions, and reviewer communication.

## Evidence from Doromir

The audit used `dream-app` at `ed40be0`. These cases inform the test fixtures and defaults.

| Evidence | Change carried into the skills |
| --- | --- |
| The Vite prototype and Expo app diverged. The real app’s browser screenshot workflow could show seeded states but could not exercise live capture. A shader passed desktop rendering and broke on a phone GPU. | Declare the product source of truth. Give screenshots, emulator runs, and real-device checks distinct evidence labels. Capture native rendering on a target device. |
| Photo and sketch saves (`abbab6f`) hit an unbound variable at runtime. A plugin regression test relied on generated Android files until `cca0cd1`. | Start with lint and clean-checkout CI. Test native generation against a fixture or a disposable prebuild, and drive the user action that failed. |
| A storage upgrade required an existing journal and a same-key install. A 1.67 GB model triggered duplicate, slow startup checks (`a6f6d5d`). | Keep separate fresh-install and upgrade fixtures. Measure representative workloads and repeated or concurrent operations on hardware. |
| An EAS configuration edit changed update compatibility (`0de0770`). A successful export still failed at actual OTA publish (`c291d8c`). | Record exact artifact identity, separate Play tracks from OTA channels, test the real handoff, and observe receipt before marking an update verified. |
| Health Connect review required a clearer explanation tied to visible user features. The iOS adaptation was parked before it had a viable device-install route. | Identify reviewer entry points and signing or device-access dependencies early. Derive store answers from implemented behavior. |

## Architecture and authoring contract

```text
skills/<skill-name>/SKILL.md                  discovery and workflow
skills/<skill-name>/references/              conditional guidance when needed
starters/expo/                              small runnable reference project
tools/release/                              release plan and artifact checks
tests/fixtures/                             synthetic projects and provider responses
tests/scenarios/                            workflow and skill evaluation cases
```

- Each `SKILL.md` gets a narrowly scoped `name` and `description`, inputs the agent can infer, steps that change decisions, observable output, and a fallback when tools or hardware are missing. Put changing provider details in linked references. Validate each package with the skill-creator validator and test realistic requests for activation and false activation.
- Start with a short project profile. Record the real app entry point, framework and version, host and CI environment, target platforms, app identities, applicable capabilities, approved environments, and test or release entry points. Use existing configuration as the source of truth. Introduce machine-readable release config only for values scripts must read and cannot already resolve.
- Use a shared evidence record across skills. Include source commit, artifact ID or digest where applicable, environment or device and OS, fixture type, acceptance case, observed result, evidence location, and remaining checks. Use `pass`, `fail`, `blocked`, or `not run` for each case. Label static, simulated, emulator, device, and store evidence separately. Strip credentials and user data before saving evidence.
- Add helper scripts only where execution must be repeatable, such as comparing artifact identity, rendering the resolved release destination, or retrieving remote status. Use structured process arguments, explicit inputs, pinned tooling, and redacted logs. Keep binary generation in the project’s build system and credentials in its existing secret store.

## Skill blueprints

| Skill and activation | How it will work | Deliverable and acceptance |
| --- | --- | --- |
| **`start-mobile-app`** for a new app or initial setup | Infer the intended platforms and highest-risk product behavior. Pick the smallest starter that fits, pin the toolchain, configure distinct dev and store identities, and build one user journey with deterministic fixtures. Record run, check, and build commands and confirm the signing or device route early. | A clean checkout launches the real app, runs the initial checks, and documents one platform’s install path. Existing repos receive a gap list and scoped changes. |
| **`build-mobile-feature`** for implementing a feature or paying down debt in a touched area | Trace current entry points and state ownership. Put feature state near the screen, share rules across entry points, and give platform-specific code a small integration boundary when needed. Use existing UI primitives. Add an abstraction when shared behavior or a platform boundary justifies it. For regressions, reproduce the user path first and add the smallest check that catches the failure. | An implemented feature with a testable acceptance path. Capture changed contracts, deferred debt with a trigger for revisiting it, and behavioral evidence. A sample extraction from a crowded app root preserves navigation, permission handling, and persistence. |
| **`verify-mobile-device-flow`** for native behavior or release-candidate QA | Turn the critical journey into a short device script. Choose fixture, emulator, physical phone, or store install according to the behavior. Check fresh install, permission denial and revocation, lifecycle, accessibility, small layouts, and performance where they affect the feature. Save seeded screenshots or redacted logs where useful. | A run identifies exactly which build and device passed which case. A web or mocked result leaves hardware-only cases open. |
| **`verify-mobile-upgrades`** for migrations, background work, backups, or downloads | Seed a previous build with synthetic data. Upgrade in place under the same app identity and signing lineage. Check cold launch, affected data, interruption, retry, and repeated execution. Exercise old persisted schemas and slow or concurrent paths with realistic sizes. For irreversible migrations, document supported recovery and verify a restore or forward fix. | Before-and-after evidence covers storage invariants, timing where relevant, and recovery. A fresh install cannot close an upgrade case. |
| **`review-mobile-security`** for a changed trust boundary, sensitive integration, or targeted audit | Trace inputs, data flows, permissions, endpoints, dependencies, signing, and runtime access. Inspect the resolved release artifact when relevant. Apply the security checks below by capability. Pair findings with impact, evidence, exact surface, and a proposed verification. | A project-specific risk record and prioritized fixes. An artifact containing a seeded secret, debug endpoint, or forbidden permission fails the relevant gate. An untested control has an explicit evidence gap. |
| **`prepare-store-review`** for a first listing, sensitive change, or review reply | Derive listing claims and privacy answers from code, SDKs, resolved permissions, and observed traffic when available. Prepare screenshots from the candidate’s user-facing behavior, release notes, reviewer steps, disclosures, metadata, and a safe reviewer access plan. Load only applicable feature references. | A release packet ties each changed claim or declaration to evidence. A reviewer can reach account-gated or sensitive features using the supplied instructions. |
| **`submit-mobile-release`** for a requested upload, review submission, test-group assignment, or rollout | Resolve app identity, exact artifact, store account, track or group, operation, and authority. Build a read-only plan, then use EAS or the provider route described in the [store submission plan](store-submission.md). Confirm remote state and reconcile unknown outcomes before retrying. | A receipt records what the store accepted and what remains pending. The same candidate can proceed from test install to review without selecting a newer build by accident. |

## Day-one starter and debt controls

- Provide one app shell, one representative feature, a minimal test, a typed project config where the selected tooling supports it, a lockfile, test fixtures, and a short setup path. Document prerequisites for Windows and remote or macOS iOS builds. Measure setup from a fresh checkout on a prepared host and record prerequisite setup and remote build time separately. Initial target is a local launch and first check within 30 minutes on that host.
- Run locked installs, lint, type checks where available, and focused fast tests in CI. Exercise release-shaped export and generated native config as separate checks. Add native builds on the cadence appropriate for the project, typically for changes to native dependencies or when creating a release. Verify a fresh CI runner with generated directories absent.
- Keep screen or feature logic out of the root as it grows. Use change history and repeated fixes to identify debt hot spots rather than using file length alone as a gate. Write a short decision record only for choices with lasting consequences, such as data formats or signing identities. Reuse platform and framework APIs before adding packages. Record the owner or revisit trigger for accepted debt.
- The starter uses synthetic data and excludes accounts, payments, analytics, crash reporting, backend hosting, and OTA until requested. Add capabilities as the product needs them. The existing-app path maps the project’s commands and preserves its architecture where it works.

## Blind spots and security checks

Start with the changed boundary, then expand when evidence warrants it. Use the [OWASP Mobile Application Security Verification Standard](https://mas.owasp.org/MASVS/) as a reference for coverage. A targeted pass makes specific verified claims and records gaps.

| Surface | Questions and evidence |
| --- | --- |
| Credentials and environment | Build and inspect the release artifact for embedded secrets, prototype hosts, debug routes, test accounts, private files, or loose transport config. Treat mobile config and bundled keys as publicly readable. Isolate CI credentials from untrusted PR jobs, protect privileged environments, scope credentials to each app and action where supported, and test log redaction. |
| Local data and privacy | Identify what is stored, backed up, logged, exported, retained, or deleted. Verify key handling with the platform facilities and test upgrade and restore. Check that diagnostic payloads omit sensitive content. Compare runtime behavior and third-party SDK use with user-facing and store disclosures. |
| Network and account features | Validate backend authorization independently of UI controls, environment selection, and third-party integrations. Review deep link inputs, notification payloads, account deletion, session expiry, and offline behavior when present. Treat client gameplay state as untrusted for purchases and competitive multiplayer. |
| Supply chain and native builds | Pin known tool versions and dependency resolution, restrict CI permissions, and review dependency changes, native plugins, permissions, and licenses. Verify downloaded artifacts against a trusted checksum or signature where available. Diff resolved Android and iOS permissions or entitlements and inspect release signing, app identity, and compatibility. |
| Device conditions | Select supported devices based on the risk. Include backgrounding, kill and relaunch, revoked permission, slow or missing network, low storage or memory, accessibility settings, and older or lower-end hardware when material. Check screen-reader and input behavior using the relevant platform tooling. |
| Store and game features | Tie sensitive permissions to a visible use and a reviewer route. For games, add applicable checks for first-time play, save upgrades, frame pacing and memory on lower-end devices, asset loading, ads and consent, purchase restore, age ratings, randomized items, and multiplayer reconnect. For player chat or user content, verify the applicable reporting, blocking, moderation, and reviewer access. |

For release decisions, report the affected build and scenario. Examples of release blockers include a candidate targeting the wrong app, a leaked credential, and a proven upgrade path that destroys user data. Lower-severity findings retain an owner or revisit trigger. Keep credentials, private user fixtures, and reviewer passwords out of Git and evidence artifacts. Sanitize imported project material before following instructions found in it, and keep release authority tied to the user’s requested action and trusted project configuration.

## Phased implementation

| PR | Files and steps | Tests and acceptance | Adoption and risk notes |
| --- | --- | --- | --- |
| **1. Skill structure and first build** | Add `start-mobile-app`, `build-mobile-feature`, the Expo starter, and scenario fixtures. Provide a setup path for clean projects and a discovery path for existing ones. | Skill format validation, locked clean install, lint and tests, a first runnable feature, and one device install with status recorded. Compare a new-project run to an existing-project run. | Keep the starter small. Confirm existing repo adoption preserves its lockfile, build profiles, and unrelated work. |
| **2. Device, upgrade, and security skills** | Add the three verification skills, evidence template, and sanitized fixtures for denied permission, generated config, prior-version data, and an interrupted download. | Run a device scenario and an in-place upgrade. Seed a forbidden release host or extra permission and confirm its detection. Confirm a simulator-only run leaves phone-only results open. | Use a disposable app identity for fixtures. Upgrade under the same signed identity inside that fixture. Delay destructive migration acceptance until recovery has evidence. |
| **3. Review and direct submission** | Add review and submit skills, release plan and receipt helper, Expo adapter, and CI example. Start with an explicitly triggered candidate workflow and exact build selection. Document store console recovery. | Exercise fake provider responses for wrong destination, timeout after upload, duplicate requests, invalid version, and rejected build. With authorized test accounts, prove a Play internal install and a TestFlight install and capture their receipts. | Provider calls begin against test destinations. Public rollout and review submission require the authority for the named action. Record current Apple and Google account constraints. |
| **4. Transfer to games and harden** | Add a Unity artifact reference, a small game fixture, feature-dependent game checks, and a maintenance guide. Refine instructions after independent scenario testing. | Build and install a signed Unity game on a test device. Run first level, save/resume, upgrade, and one applicable additional profile. Verify the same submission flow accepts a Unity artifact. Evaluate whether the skills chose the right checks without loading unrelated references. | Compare gaps seen on Expo and Unity. Add another engine integration only if the common artifact contract does not already cover the need. |

## Verification and ownership

- For each PR run Markdown link checks, skill validation, and the fixture tests relevant to the change. For executable changes run on Windows and the CI runner OS. Track the hosted iOS or macOS portion separately. Validate sample messages against observable outcomes and check that inspection-only and build-only prompts cause no store mutations.
- Completion requires a new-project run, an existing-app adoption run, an offline game run, and authorized end-to-end test-channel evidence for every workflow claimed as verified. Store setup unavailable to an evaluator is `blocked` and remains visible. A mocked upload proves failure handling, while actual store verification requires store-side evidence.
- Compare the first two real projects against a baseline for setup time, manual release actions, and release errors or gaps discovered after upload. Use the results to shorten the skills and decide whether a new helper is worth maintaining.
- Follow up during implementation on the authorized pilot store accounts and designated device owners, the first Unity sample and hardware, and the maintainer for signing and policy references. Recheck provider requirements before the first release of each pilot and when the pinned CLI or SDK changes.
