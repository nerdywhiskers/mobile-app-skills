# From an idea to a first version

Start with what the user already told you. Inspect relevant project files before asking about technical constraints. Ask two or three related questions per round and wait for answers. Offer concrete choices and a recommendation when helpful. Stop once you can describe the first useful task, how to test it and the constraints that change the design.

## First conversation

- Who will use this, and what are they trying to do today?
- What should someone finish in their first session? For a game, what does the player do, and what counts as progress?
- Where should it work first, and is this a prototype, private pilot or public release?

## Follow the answers

Pick only relevant questions. Explain why a tradeoff matters in everyday language.

| Signal | Useful follow-up |
| --- | --- |
| Saved work | What must survive closing the app, losing a connection or losing the phone? Is a backup or export necessary? |
| Accounts or collaboration | Who can view, edit or delete each item? What happens if two people change it offline? |
| Sensitive data or external services | What must stay on the device? What may leave it, who receives it and when should it be deleted? Use synthetic examples. |
| Hardware, payment or reminders | Which devices can we test? What should happen if access is denied, payment is interrupted or the phone is locked? |
| Interface | Where will people use it? Are there visual references, accessibility needs or constraints such as one-handed use? |
| Game | How long is a session? What happens when a call interrupts play? Which devices should run smoothly? |
| Competing priorities | Which feature would make this worth keeping? What can wait? Are there deadlines, ongoing cost limits or tools we need to keep? |

## Choose a stack

Keep an existing or requested stack unless a concrete incompatibility needs discussion. For new projects, recommend one option and explain the main tradeoff. Consider team skills, host and device access, maintenance cost and the hardest capability. Check current support for that capability before committing to a tool.

- For a conventional cross-platform app, consider Expo with React Native when the required native integrations fit. For a game requiring a full engine, consider Unity. See [starter recipes](starter-recipes.md).
- For a platform-specific integration, consider the native SDK. If the team already maintains Flutter or another engine, weigh reuse before adding a toolchain. See [Linux and WSL builds](linux-wsl-builds.md) where relevant.
- Test the riskiest assumption with the smallest realistic experiment. For example, verify a locked-phone reminder on a supported device before building the scheduling UI. Mark unavailable evidence explicitly.

## Brief and handoff

Use the conversation, existing issue or project notes. For ongoing work without a home for requirements, offer one short project file. Keep consequential decisions and their revisit triggers together. Distinguish user requirements, assumptions and unresolved choices. Update the same brief when scope changes.

Example after interviewing a field worker

| Item | First version |
| --- | --- |
| Outcome | Record a field note without reception and find it after restarting the phone. |
| Scope | Android pilot, plain text and history. Defer accounts, photos and sharing. |
| Choice | Use the team's existing Flutter app and local storage. Device loss would lose notes. Pilot uses disposable data. Revisit backup before collecting irreplaceable records. |
| Success | In airplane mode, save a note, close and reopen the app. The same text appears once. |
| Recovery | Simulate a failed write. Show the unsaved draft, then retry without creating a duplicate. |
| Usability | With large text and the keyboard open, a first-time tester can find Save without hints. |
| Open question | Which Android phone is available for the pilot? |

Carry these cases into implementation and verification. A test fixture can establish retry logic. Observe a first-time user separately before claiming the flow is easy to use.
