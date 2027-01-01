# Mobile App Skills

Eight portable Agent Skills for taking a mobile app or game from an initial idea through a tested first feature, upgrades and release. Use any skill independently in an existing project.

## Install

Open a terminal in your **app or game project**. With Node.js 22.20 or newer and GitHub access to this repository, run:

```sh
npx skills@1.9.1 add nerdywhiskers/mobile-app-skills --copy
```

Select the skills and agents you use, then open a fresh agent session in the project. Add `--global` to install for your user across projects.

To install all eight and target every supported agent without prompts, run:

```sh
npx skills@1.9.1 add nerdywhiskers/mobile-app-skills --all --copy
```

Check the installer summary for skipped agents. If the installer can't access the repository, clone it with `gh repo clone nerdywhiskers/mobile-app-skills`, then rerun the install command from your app project with the full path to the clone in place of `nerdywhiskers/mobile-app-skills`. If you prefer to skip Node.js, copy the complete folders under `skills/` into your agent's skills directory. [Manual paths and hosted-agent setup](docs/install.md)

## Start with an idea

Try this prompt in your agent.

> Use start-mobile-app to help me plan a field journal. Interview me before choosing a framework. Stop after the brief.

The agent asks a few questions at a time about who will use the app, what they need to accomplish and where it must work. Follow-ups depend on your answers. For a field journal, the agent might ask whether notes need to survive a lost phone or only an app restart.

The [interview guide](skills/start-mobile-app/references/interview.md) includes an example brief with scope, tradeoffs, a success case and a recovery case. Keep it in the conversation, an existing issue or project notes. When ready, try the following.

> Build the first journey from the brief. Test saving offline, retrying a failed save and reopening the app. Tell me what you verified on a device.

For a focused change, go directly to the relevant skill. For example, ask build-mobile-feature to fix a navigation issue. The agent reuses the existing stack and skips the product interview.

## Skills

| Skill | Use it for |
| --- | --- |
| [Start a mobile app](skills/start-mobile-app/SKILL.md) | Requirements interviews, first-version planning, setup and a working user journey |
| [Build a mobile feature](skills/build-mobile-feature/SKILL.md) | Feature implementation, bug fixes, and targeted refactoring |
| [Verify a device flow](skills/verify-mobile-device-flow/SKILL.md) | Native behavior, visual checks, and store-candidate testing |
| [Verify an upgrade](skills/verify-mobile-upgrades/SKILL.md) | Persistent data, migration, downloads, and recovery |
| [Review mobile security](skills/review-mobile-security/SKILL.md) | Defensive source, configuration, and release-artifact review |
| [Prepare store review](skills/prepare-store-review/SKILL.md) | Store listings, reviewer instructions, and privacy evidence |
| [Submit a mobile release](skills/submit-mobile-release/SKILL.md) | Exact-build upload, TestFlight or Play testing, review, and release |
| [Automate store releases](skills/automate-store-releases/SKILL.md) | Agent or CI that uploads, rolls out, and monitors releases on Google Play or Apple App Store |

For projects using native Android, React Native, Flutter, or a game engine, see [Linux and WSL builds without Expo](skills/start-mobile-app/references/linux-wsl-builds.md) and [direct store upload without Expo](skills/submit-mobile-release/references/store-upload.md#upload-without-expo).

## Verification and releases

Reuse the same acceptance cases as the app evolves. A simulated failure can verify retry logic. A device check can verify the keyboard leaves Save reachable. An upgrade check can show whether an older note survives a change to storage.

Release automation setup uses local configuration and fake providers by default. Specify the exact build, destination and operation for live work. Upload, tester distribution, review submission and public release are separate actions.

## Check the skills

With Python 3.9+ and PyYAML installed, run python tests/validate.py from the repository root to check skill metadata and local Markdown file links. Use the [evaluation scenarios](tests/scenarios/skills.md) to test agent decisions in disposable projects. Record what actually ran and any remaining device or provider checks.
