# Install Mobile App Skills

These seven skills follow the [Agent Skills standard](https://agentskills.io/specification). Copy or install each complete skill directory so its `SKILL.md` and any `references/` stay together. Workspace installs apply to one app or game. Personal installs apply to projects opened with that agent on the same machine.

## Quick install for one or many agents

Clone this private repository using a GitHub account with access. Run the installer from the app or game repository where you want the skills available. Substitute your local paths in the examples.

```powershell
gh repo clone nerdywhiskers/mobile-app-skills F:/OpenCode/mobile-app-skills
Set-Location F:/OpenCode/my-mobile-app
$mobileSkillsSource = 'F:/OpenCode/mobile-app-skills'

# Preview the seven skills without installing.
npx skills@1.9.1 add $mobileSkillsSource --list

# Select the skills and agents interactively.
npx skills@1.9.1 add $mobileSkillsSource --copy
```

The installer requires Node.js 22.20 or later. On macOS or Linux, use the same `npx` commands with the literal path to the clone in quotes. Git with existing GitHub or SSH authentication also works for the clone. [Installer documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)

Choose one of these alternatives if you already know the scope:

```powershell
# All seven skills for selected agents in this project.
npx skills@1.9.1 add $mobileSkillsSource --skill '*' -a codex claude-code opencode --copy

# All seven skills, targeting every supported agent without prompts.
npx skills@1.9.1 add $mobileSkillsSource --all --copy

# One skill available to Codex across local projects.
npx skills@1.9.1 add $mobileSkillsSource --skill submit-mobile-release -a codex --global --copy
```

The `--all` command targets the installer's full agent list and can skip tools when their project directories are absent. Check its summary. Some tools already discover the shared `.agents/skills/` copy. For any remaining tool, use the manual path below or the [installer's agent directory](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). `--copy` keeps installed files usable independently of this checkout. After a `git pull` in the source checkout, rerun the intended install command to refresh the copies. Review local changes before reinstalling a skill with the same name.

## Manual installation

In the destination below, place the skill folder directly under the skills root. For example, Codex should find `.agents/skills/submit-mobile-release/SKILL.md` and `.agents/skills/submit-mobile-release/references/store-upload.md` in your app project. To install all seven manually, copy the seven child folders from this repo's `skills/` directory into the chosen root.

| Agent | Workspace root | Personal root | Documentation |
| --- | --- | --- | --- |
| Codex CLI and IDE | `.agents/skills/` | `~/.agents/skills/` | [Codex](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | [Claude Code](https://code.claude.com/docs/en/skills) |
| Cursor and Grok Build Agents Window | `.agents/skills/` | `~/.agents/skills/` | [Agent skills](https://docs.grok.com/build/agents-window/skills) |
| Grok Build terminal | `.grok/skills/` | `~/.grok/skills/` | [Agent skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot and VS Code | `.github/skills/` | `~/.copilot/skills/` where supported | [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) · [VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` | [Gemini CLI](https://geminicli.com/docs/cli/skills/) |
| OpenCode | `.opencode/skills/` or `.agents/skills/` | `~/.config/opencode/skills/` or `~/.agents/skills/` | [OpenCode](https://opencode.ai/docs/skills/) |
| Devin Local and Windsurf | `.agents/skills/` | `~/.agents/skills/` for Devin Local | [Devin Local and legacy Windsurf paths](https://docs.devin.ai/desktop/devin-local/customizations) |
| Cline | `.cline/skills/` | `~/.cline/skills/` | [Cline](https://docs.cline.bot/customization/skills) |
| Roo Code | `.roo/skills/` | `~/.roo/skills/` | [Roo Code](https://roocodeinc.github.io/Roo-Code/features/skills/) |
| Amp | `.agents/skills/` | `~/.config/agents/skills/` | [Amp](https://ampcode.com/docs/customize/skills) |
| Kiro | `.kiro/skills/` | `~/.kiro/skills/` on IDE and CLI | [Kiro](https://kiro.dev/docs/skills/) |
| Google Antigravity App and CLI | `.agents/skills/` | `~/.gemini/config/skills/` | [Antigravity, including IDE-specific paths](https://antigravity.google/docs/skills) |
| OpenClaw | `skills/` within the agent workspace | `~/.openclaw/skills/` | [OpenClaw](https://docs.openclaw.ai/tools/skills) |

If two agents on your machine both discover `.agents/skills/`, one workspace copy is enough. For another tool that supports Agent Skills, use its documented skills root or local-folder import. If it can read project files but has no skill loader, point it to the specific `SKILL.md` and ask it to follow the instructions. For example, “Read `skills/prepare-store-review/SKILL.md` and prepare review notes for this candidate.”

## Hosted agents and Claude web or desktop

For an agent running in a remote checkout, place the desired folders in that workspace's supported directory and make them available to the remote agent through its repository or workspace setup. Check that the hosted session can read both the skill and its references. Your machine's personal directories are local.

Claude's account-level custom skills use one ZIP per skill. For example, from this repo's root in PowerShell:

```powershell
Compress-Archive -Path ./skills/prepare-store-review -DestinationPath ./prepare-store-review.zip
```

The ZIP should contain `prepare-store-review/SKILL.md` and `prepare-store-review/references/`. Upload the ZIP through **Customize → Skills → Create skill → Upload a skill**, then enable it. Repeat for the skills you want. Enable code execution and file creation if required by your Claude account. [Claude custom skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Verify discovery

Open a fresh session in the destination workspace. Check the tool's skills list or ask it to load `prepare-store-review` and summarize its inputs. Codex supports `$prepare-store-review` and Claude Code supports `/prepare-store-review`. Gemini CLI supports `/skills list` and `/skills reload`. For other agents, use the tool's documented picker or name the skill in your request.

If a skill is missing, check the workspace location, trust settings, and whether `SKILL.md` is inside the named skill folder. If it shows up twice, check for duplicate workspace and personal copies. Store credentials and signing remain in the destination project's existing toolchain.
