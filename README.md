# Mobile App Skills

Seven portable Agent Skills for taking a mobile app or game from initial setup to a verified release.

| Skill | Use it for |
| --- | --- |
| [Start a mobile app](skills/start-mobile-app/SKILL.md) | A clean setup and first working user journey in Expo or Unity |
| [Build a mobile feature](skills/build-mobile-feature/SKILL.md) | Feature implementation, bug fixes, and targeted refactoring |
| [Verify a device flow](skills/verify-mobile-device-flow/SKILL.md) | Native behavior, visual checks, and store-candidate testing |
| [Verify an upgrade](skills/verify-mobile-upgrades/SKILL.md) | Persistent data, migration, downloads, and recovery |
| [Review mobile security](skills/review-mobile-security/SKILL.md) | Defensive source, configuration, and release-artifact review |
| [Prepare store review](skills/prepare-store-review/SKILL.md) | Store listings, reviewer instructions, and privacy evidence |
| [Submit a mobile release](skills/submit-mobile-release/SKILL.md) | Exact-build upload, TestFlight or Play testing, review, and release |

See [installation instructions](docs/install.md) for a single command that targets all agents supported by the installer, per-agent paths, and manual installation from this private repository.

The [implementation plan](docs/plans/2026-12-01-mobile-app-skills.md) and [store submission plan](docs/plans/store-submission.md) describe the broader project. The skills use existing framework and store tooling. The standalone starter project and project-specific CI automation are separate deliverables. [Evaluation scenarios](tests/scenarios/skills.md) describe the expected decisions and results.
