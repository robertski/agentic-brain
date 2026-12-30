# Agentic Brain

**Free long-term memory for your AI chats, kept in your own Google Drive or a local folder.**

Have you kept one chat open for a year because it is your memory? A chat is not memory. Long chats can get compressed, and details get lost. Here you decide what to save, and you can open it any time.

- **Pick up whenever you want.** Open a new chat tomorrow or next month and continue from your last save.
- **Keep your documents in order.** Add a resume or a contract, and the assistant can file it and list it by itself, so a later chat can find it. The app must be able to save to your Brain. You can [turn this on or off](docs/getting-started.md#keep-your-documents-organized).
- **Get a tip when to switch.** It can suggest when to save, start a new chat or move to another app. You decide.
- **Move between ChatGPT and Claude.** Each has read a checkpoint the other saved in Google Drive. The newer one-line prompts are tested only with Claude so far. See [what is tested](#what-is-tested-so-far).
- **Own your data.** Your notes are plain files in your own storage, not locked inside one app.

More reasons are in [Why use it](#why-use-it).

## Start a new chat where the last one stopped

Close a chat halfway through a workshop plan. Open a fresh chat, give it three files and ask what comes next. You can read the same notes your assistant is using.

See it happen in a [recorded example](examples/recorded-session.md): real replies from Claude, with made-up data.

Agentic Brain is a starter kit of Markdown files, prompts and handoff templates. **v0.1 preview** saves your progress when you ask. Filing documents can run by itself if you turn it on, in an app that can save to your Brain. The kit is free and open source. It requires no background service or API key. Your AI app and storage keep their own plans and limits.

## What is tested so far

| | Claude | ChatGPT | Codex |
|---|---|---|---|
| Save, and work from files another app saved | Tested | Tested | Tested |
| The one-line prompts on this page, filing and advice | Tested, mostly one try each | Not yet | Not yet |
| Phone apps | Not yet | Not yet | Not applicable |

The first row was tested on 26 December 2026 with longer prompts. Claude tests ran in Claude Code sessions, except the first row, which also used Claude chats. Everything used made-up files. See [the full list](docs/getting-started.md#what-has-been-tested).

## Start here

1. Download this repository using **Code → Download ZIP**, then extract it.
2. Copy the [starter](starter/) folder to a private place, outside the folder you downloaded. Rename the copy **My Brain**.
3. Choose **one** home for the working copy. Agentic Brain does not sync between homes.

| Home | Choose it when | Made for | Guide |
|---|---|---|---|
| Google Drive | You use several apps, or your phone | ChatGPT, Claude, Codex and Claude Code, once each is connected to Drive | [Drive setup](docs/getting-started.md#google-drive) |
| Folder on your PC or Mac | You only use coding agents on one computer | Codex and Claude Code on that computer | [Local setup](docs/getting-started.md#local-folder) |
| Private Git (beta) | You know Git and want version history | Codex and Claude Code. You or the agent run the Git commands | [Git setup](docs/getting-started.md#private-git) |

Not sure? Choose Google Drive. See [how to connect each app](docs/getting-started.md#step-3-choose-one-home). Want to try it first? Keep the folder on your computer and attach the three files to a chat. You can connect Drive later.

**Do I need a Project?** No. Any chat that can open your three files works. In ChatGPT or Claude, a Project is a convenience that saves you from pointing to the files each time. Coding agents use the folder itself. Without one, attach the files and paste the prompt in the first message of each new chat. See [the steps for each app](docs/getting-started.md#do-i-need-a-project).

Open `BRAIN.md` in a plain text editor, such as Notepad. Fill in your name, where the files live and the folder's path or link. Leave the made-up workshop in `CURRENT.md` for the first test. The third file, `BIZSPEC_INDEX.md`, is the catalog of your topics and documents. **Auto-file my documents** starts as `off`. Set it to `on` if you want documents filed without asking first.

The [full instructions](docs/getting-started.md) explain every step, list all the prompts and play out [five scenarios](docs/getting-started.md#part-3-five-scenarios). You can use the files as they are or [make them yours](examples/personalized-brain.md).

## First chat

Give the assistant the three files in your copy and paste this. `BRAIN.md` holds the rules, so the prompt can be short.

```text
Read my Brain files. Where did we leave off, and what's next?
```

It should say **five minutes are reserved for introductions** and the next task is **one ten-minute feedback exercise**. The discussion example is still open.

## Prove it works in a new chat

Change `Checkpoint: initial` in your copy of `CURRENT.md` to a short phrase of your choice. Save the file. Start a fresh chat and give it the three files again. If you attach files, attach the version you just saved.

```text
Read my Brain files again. What is the exact checkpoint, and what's next?
```

A pass requires your new phrase and the same next task. If the answer is stale, [check the source](docs/getting-started.md#troubleshooting) before continuing.

## Use it every day

1. **Put in your own work.** In `CURRENT.md`, replace the workshop with your goal, what is done, one open question and the next action. Put today's date and a short phrase after `Checkpoint`, and today's date after `Last verified`. Delete the last line, which says it is an example. In `BIZSPEC_INDEX.md`, delete the line about the workshop. A few lines are enough.
2. **Start each chat** with your three files and the first prompt above.
3. **Save before you leave.** Nothing saves your progress by itself. Paste this:

```text
Save a checkpoint. Show me the change first.
```

Read the change, then reply `Approved`. If the app can edit your file, it saves and checks it. If you attached copies, it gives you the full text. Paste that over everything in your own `CURRENT.md` and save. Next time, attach that new version.

## Why use it

- **Save what matters to you.** Keep decisions, progress, a list, a draft blog post or the next step. You choose what goes in.
- **Read it yourself.** Ever wonder what you talked about? Open your saved notes any time, without asking an agent.
- **Keep going when you hit a limit.** Out of usage in one app but have room in another? [Pick up there](prompts/switch-account.md) from your last save.
- **Get a second opinion.** Have one agent check another's work. Ask ChatGPT to review what Claude did, or the other way round.
- **Ready for the next agent.** The files are plain text, so a new agent that can read them has what it needs. So far this is tested with ChatGPT, Claude and Codex only.

## After your first checkpoint

- [Learn more about saving](docs/getting-started.md#3-save) or [hand the work to another agent](docs/getting-started.md#scenario-3-chatgpt-writes-claude-reviews).
- [Explore a larger fictional workspace](examples/sample-brain/) and [add structured records](templates/brain/).
- [See all features and what is planned](docs/roadmap.md).
- [See how the pieces fit together](docs/working-model.md) and [which files to attach](docs/linking-files.md).
- [Read the protocol](docs/brain-protocol.md), [review the architecture](docs/architecture.md) or [contribute](CONTRIBUTING.md).

**Preview limits.** Access depends on the tools available to your assistant. Uploaded copies can go stale. Git operations are manual. The starter cannot silently sync files, restore unsaved chat text or restart a frozen app. [Brain Channel](docs/brain-channel.md) and the [local patch experiment](docs/incremental-patch-spike.md) are optional experiments.

See the [preview release notes](RELEASE_NOTES.md). Keep real work private. Never commit your live Brain to the starter. See [security and privacy](SECURITY.md).

## Free to use, better with your help

I built this system and it is free for you to use. Help me make it better: tell me what broke, what confused you or what you would change. See [how to contribute](CONTRIBUTING.md).

Use it at your own risk. It comes with no warranty, as the [Apache 2.0 license](LICENSE) explains. Keep your own backup of anything important.

Licensed under [Apache 2.0](LICENSE). See [NOTICE](NOTICE).
