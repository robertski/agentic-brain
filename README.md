# Agentic Brain

**Free long-term memory for your AI chats, kept in your own Google Drive or a local folder.**

Have you kept one chat open for a year because it is your memory? A chat is not memory. Long chats can get compressed, and details get lost. Here you decide what to save, and you can open it any time.

- **Pick up whenever you want.** Open a new chat tomorrow or next month and continue from your last save.
- **Work across agents.** ChatGPT and Claude can share the same notes and hand work to each other.
- **Own your data.** Your notes are plain files in your own storage. When a new agent comes out, point it at the same files.

More reasons are in [Why use it](#why-use-it).

## Start a new chat where the last one stopped

Close a chat halfway through a workshop plan. Open a fresh chat in ChatGPT or Claude. Give it three files and ask what comes next. You can inspect the same notes your assistant is using.

Agentic Brain is a starter kit of Markdown files, prompts and handoff templates. **v0.1 preview** works with manual saves. The kit is free and open source. It requires no background service or API key. Your AI app and storage keep their own plans and limits.

## Start here

1. Download this repository using **Code → Download ZIP**, then extract it.
2. Copy only the [starter](starter/) folder to your own private location. Rename the copy **My Brain**. Keep your working files outside this distribution repository.
3. Choose **one** home for the working copy.

| Where you work | First step | Guide |
|---|---|---|
| Google Drive | Upload My Brain to a private folder. Point your assistant to the three files. | [Drive setup](docs/getting-started.md#google-drive) |
| Local files | Open My Brain in a file-aware assistant or attach the files manually. | [Local setup](docs/getting-started.md#local-folder) |
| Git | Initialise a separate repository in My Brain. Keep any remote private. | [Git setup](docs/getting-started.md#private-git) |

**Do I need a Project?** No. Any chat that can open your three files works. In ChatGPT or Claude, a Project is a convenience that saves you from pointing to the files each time. Coding agents use the folder itself. Without one, attach the files and paste the prompt in the first message of each new chat. See [the steps for each app](docs/getting-started.md#do-i-need-a-project).

Fill in the owner, storage and location fields in `BRAIN.md`. Start with the fictional workshop in `CURRENT.md`. The third file, `BIZSPEC_INDEX.md`, points to additional work when you have it.

Want to see it first? [Four examples](docs/see-it-in-action.md) show exactly what to attach and paste.

## First chat

Give the assistant access to the three files in your copy. Paste this prompt.

```text
Read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md from My Brain.
Tell me whether you read live files or snapshots.
What have we finished, what is still open and what should I do next?
Read only. If anything is missing, name the missing file and stop.
```

It should say **five minutes are reserved for introductions** and the next task is **one ten-minute feedback exercise**. The discussion example is still open.

## Prove it works in a new chat

Change `Checkpoint: initial` in your copy of `CURRENT.md` to a short phrase of your choice. Save it outside the conversation. Commit it if you use Git. Start a fresh chat and give it access to the saved files. Reattach the latest versions if you use uploads.

```text
Read the three files from My Brain again. Tell me the exact checkpoint
and the next action. Name your source. Stop if you cannot verify them.
```

A pass requires your new phrase and the same next task. If the answer is stale, [check the source](docs/getting-started.md#troubleshooting) before continuing. Replace the fictional workshop with your real objective once this works.

## Why use it

- **Save what matters to you.** Keep decisions, progress, a list, a draft blog post or the next step. You choose what goes in.
- **Read it yourself.** Ever wonder what you talked about? Open your saved notes any time, without asking an agent.
- **Keep going when you hit a limit.** Out of usage in one app but have room in another? [Pick up there](prompts/switch-account.md) from your last save.
- **Get a second opinion.** Have one agent check another's work. Ask ChatGPT to review what Claude did, or the other way round.
- **Ready for the next agent.** If a new agent can read your files, it can pick up your work. So far this is tested with ChatGPT and Claude.

## After your first checkpoint

- [Save progress](prompts/checkpoint.md) or [hand the work to another agent](prompts/create-handoff.md).
- [Explore a larger fictional workspace](examples/sample-brain/) and [add structured records](templates/brain/).
- [See how the pieces fit together](docs/working-model.md) and [which files to attach](docs/linking-files.md).
- [Read the protocol](docs/brain-protocol.md), [review the architecture](docs/architecture.md) or [contribute](CONTRIBUTING.md).

**Preview limits.** Access depends on the tools available to your assistant. Uploaded copies can go stale. Git operations are manual. The starter cannot silently sync files, restore unsaved chat text or restart a frozen app. [Brain Channel](docs/brain-channel.md) and the [local patch experiment](docs/incremental-patch-spike.md) are optional experiments.

See the [preview release notes](RELEASE_NOTES.md). Keep real work private. Never commit your live Brain to the starter. See [security and privacy](SECURITY.md).

## Free to use, better with your help

I built this system and it is free for you to use. Help me make it better: tell me what broke, what confused you or what you would change. See [how to contribute](CONTRIBUTING.md).

Use it at your own risk. It comes with no warranty, as the [Apache 2.0 license](LICENSE) explains. Keep your own backup of anything important.

Licensed under [Apache 2.0](LICENSE). See [NOTICE](NOTICE).
