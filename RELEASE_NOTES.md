# v0.1 preview

**Free long-term memory for your AI chats, kept in your own Google Drive or a local folder.**

Have you kept one chat open for a year because it is your memory? A chat is not memory. Long chats can get compressed, and details get lost. Here you decide what to save, and you can open it any time.

- **Pick up whenever you want.** Open a new chat tomorrow or next month and continue from your last save.
- **Keep your documents in order.** The assistant can file a document you add and list it for later. Turn this on or off with one line. So far this is tested only with Claude.
- **Get a tip when to switch.** It can suggest when to save, start a new chat or move to another app. You decide. So far this is tested only with Claude.
- **Move between ChatGPT and Claude.** Each has read a checkpoint the other saved in Google Drive. The newer short prompts have recorded tests only with Claude so far. The owner has also tried them in ChatGPT.
- **Own your data.** Your notes are plain files in your own storage, not locked inside one app.

More reasons are in [Why use it](README.md#why-use-it).

Agentic Brain gives a new chat a small, inspectable record of prior work.
You choose what to save. Anything you did not save stays in the old chat.

- Start with [three editable files](starter/) on Google Drive, in a local folder or in private Git.
- [No Project required](docs/getting-started.md#do-i-need-a-project) in ChatGPT, Claude or a coding agent. A Project is optional.
- [Test continuity](docs/getting-started.md#test-it-any-time) with a phrase chosen outside the chat.
- Use linked returns and a short lifecycle log for larger handoffs. A single small review can stay inline.
- Read a [recorded example](examples/recorded-session.md) of a save and a new chat picking it up. The replies are real and the data is made up.
- See [a larger filled-in example](examples/sample-brain/README.md) for work across several chats.

This preview is a protocol and starter kit. Storage, model access and permissions are user-managed. Git support consists of manual commands. Automatic synchronization, continuous background messaging and recovery of unsaved chat content are outside this preview.

See [features and roadmap](docs/roadmap.md) for what works, what is experimental and what may come later.

For earlier workspaces, preserve the original IDs and any inline returns. Back up your current files before applying template changes. Copy new fields individually to avoid overwriting personal records.

## Tested and untested recovery

ChatGPT and Claude each recovered the same state and next action from one synthetic checkpoint saved in Google Drive. The Claude session was resumed from a summary that did not contain the checkpoint's values.

The recovery answer matched all five expected values. Its message was missing a required expiry. The [channel guide](docs/brain-channel.md#offline-checks) includes an optional offline check for this case.

Later tests on 26 December 2026, each with a secret checkpoint phrase that was only in the files:

- ChatGPT saved a checkpoint to Drive and a completely new Claude chat read it exactly. Claude then saved, and a new ChatGPT chat read Claude's checkpoint exactly.
- New ChatGPT and Claude chats with Drive connected found the live Brain from built-in memory alone, with nothing pasted.
- ChatGPT on the web found the Brain from a short line in Custom Instructions. The Codex desktop app ignores those instructions.
- The Codex desktop app on Windows read and saved a local folder. Claude Code on the same PC then picked up Codex's checkpoint from that folder and saved its own.

Local tests cover a fresh Git checkout, interrupted writes and delayed acknowledgements. The [interaction fixture](tools/interaction-harness/README.md) uses synthetic storage. A real application may behave differently.

The starter `BRAIN.md` holds the save, BizSpec and handoff rules, so prompts are short. On 29 December 2026 fresh Claude sessions followed them correctly with made-up files. On 30 December 2026 fresh Claude sessions tried 36 features the same way. 35 passed at first, and the last one passed after a wording fix. All 36 passed again with the final starter rules. See [what has been tested](docs/tested.md).

These cases are not tested yet:

- The short prompts in Codex or the Claude app itself. In ChatGPT the owner has tried them, but there is no recorded test.
- Claude's personal preferences as the pointer to the Brain.
- Either assistant recovering after a real chat freeze or a save that is really cut off.

## Free to use, better with your help

I built this system and it is free for you to use. Help me make it better: tell me what broke, what confused you or what you would change. See [how to contribute](CONTRIBUTING.md).

Use it at your own risk. It comes with no warranty, as the [Apache 2.0 license](LICENSE) explains. Keep your own backup of anything important.
