# Mobile App Skills

Eight portable Agent Skills for taking a mobile app or game from initial setup to a verified release, plus release automation.

## Install

Open a terminal in your **app or game project**. With Node.js 22.20 or newer and GitHub access to this private repo, run:

```sh
npx skills@1.9.1 add nerdywhiskers/mobile-app-skills --copy
```

Select the skills and agents you use, then open a fresh agent session in the project. Add `--global` to install for your user across projects.

To install all eight and target every supported agent without prompts, run:

```sh
npx skills@1.9.1 add nerdywhiskers/mobile-app-skills --all --copy
```

Check the installer summary for skipped agents. If the installer can't access the private repo, clone it with `gh repo clone nerdywhiskers/mobile-app-skills`, then rerun the install command from your app project with the full path to the clone in place of `nerdywhiskers/mobile-app-skills`. If you prefer to skip Node.js, copy the complete folders under `skills/` into your agent's skills directory. [Manual paths and hosted-agent setup](docs/install.md)

## Skills

| Skill | Use it for |
| --- | --- |
| [Start a mobile app](skills/start-mobile-app/SKILL.md) | A clean setup and first working user journey in Expo or Unity |
| [Build a mobile feature](skills/build-mobile-feature/SKILL.md) | Feature implementation, bug fixes, and targeted refactoring |
| [Verify a device flow](skills/verify-mobile-device-flow/SKILL.md) | Native behavior, visual checks, and store-candidate testing |
| [Verify an upgrade](skills/verify-mobile-upgrades/SKILL.md) | Persistent data, migration, downloads, and recovery |
| [Review mobile security](skills/review-mobile-security/SKILL.md) | Defensive source, configuration, and release-artifact review |
| [Prepare store review](skills/prepare-store-review/SKILL.md) | Store listings, reviewer instructions, and privacy evidence |
| [Submit a mobile release](skills/submit-mobile-release/SKILL.md) | Exact-build upload, TestFlight or Play testing, review, and release |
| [Automate store releases](skills/automate-store-releases/SKILL.md) | Agent or CI that uploads, rolls out, and monitors releases on Google Play or Apple App Store |

For projects using native Android, React Native, Flutter, or a game engine, see [Linux and WSL builds without Expo](skills/start-mobile-app/references/linux-wsl-builds.md) and [direct store upload without Expo](skills/submit-mobile-release/references/store-upload.md#upload-without-expo).

The [implementation plan](docs/plans/2026-12-01-mobile-app-skills.md) and [store submission plan](docs/plans/store-submission.md) describe the broader project. The skills use existing framework and store tooling. The standalone starter project and project-specific CI automation are separate deliverables. [Evaluation scenarios](tests/scenarios/skills.md) describe the expected decisions and results.
