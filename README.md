# Agentic Brain

**Free long-term memory for your AI chats, kept in your own files.**

Have you kept one chat open for a year because it is your memory? A chat is not memory. Long chats can get compressed, and details get lost. Here you decide what to save, and you can open it any time.

- **Pick up whenever you want.** Open a new chat tomorrow or next month and continue from your last save.
- **Keep your documents in order.** Add a resume or a contract, and an assistant that can save to your files puts it in a folder and lists it for later. You can [turn this on or off](docs/getting-started.md#keep-your-documents-organized).
- **Get a tip when to switch.** It can suggest when to save, start a new chat or move to another app. You decide.
- **Move between ChatGPT and Claude.** Both can work from the same files.
- **Own your data.** Your notes are plain text files that you can read yourself.

See it work in a [recorded example](examples/recorded-session.md).

## Start in three steps

You need ChatGPT or Claude, and a computer. There is nothing to install or connect.

**1. Get your files.** On the [GitHub page](https://github.com/robertski/agentic-brain), choose **Code → Download ZIP** and extract it. Copy the `starter` folder to your Documents folder and rename the copy **My Brain**. It holds three small text files with a made-up plant sale to practice on.

**2. Ask where you left off.** Start a new chat, attach the three files from My Brain and paste this:

```text
Read my Brain files. Where did we leave off, and what's next?
```

It should say that the next action is to decide how buyers will pay.

**3. Decide something and save it.** In the same chat, paste this:

```text
We will take cash and cards. Next, ask the growers for their plant lists. Save a checkpoint. Show me the change first.
```

Read the change and reply `Approved`. The chat gives you the new text for `CURRENT.md`. Copy it with the copy button. Open your own `CURRENT.md` with a text editor, such as Notepad or TextEdit, replace everything in it and save.

**That is your first save.** To see it work, open a brand-new chat, attach the three files again and paste the prompt from step 2. The new chat should know about the cards and ask for the plant lists next.

## Make it your own

1. In `BRAIN.md`, fill in the owner, storage and location lines at the top. For storage, write `local folder`.
2. In `CURRENT.md`, replace the plant sale with your own goal, what is done, one open question and the next action. Delete the last line, which says it is an example. A few lines are enough.
3. Before you leave a chat, paste the line below. Nothing saves your progress by itself.

```text
Save a checkpoint. Show me the change first.
```

Then do the same as in step 3: reply `Approved` and put the new text in your own `CURRENT.md`.

**Tired of attaching files?** Put My Brain in Google Drive and connect your apps to it. Where the app can edit your files, it saves for you. This is the best home if you use several apps. The [full guide](docs/getting-started.md#choose-one-home) shows how, and covers coding agents such as Codex and Claude Code.

## What is tested so far

| | Claude | ChatGPT | Codex |
|---|---|---|---|
| Save, and work from files another app saved | Tested | Tested | Tested |
| The short prompts | Tested, mostly one try each | Tried by the owner, no recorded test | Not yet |
| Filing documents and advice | Tested, mostly one try each | Not yet | Not yet |
| Phone apps | Not yet | Not yet | Not applicable |

The first row used longer prompts. See [all test results](docs/tested.md).

## Why use it

- **Save what matters to you.** Keep decisions, progress, a list, a draft blog post or the next step.
- **Read it yourself.** Ever wonder what you talked about? Open your saved notes any time, without asking an agent.
- **Keep going when you hit a limit.** Out of usage in one app but have room in another? Pick up there from your last save.
- **Get a second opinion.** [Have one agent check another's work](docs/scenarios.md#scenario-3-chatgpt-writes-claude-reviews).
- **Ready for the next agent.** The files are plain text, so a new agent that can read them has what it needs. So far this is tested with ChatGPT, Claude and Codex only.

## Learn more

- [Full guide](docs/getting-started.md): Google Drive, daily use, documents, advice and all the prompts
- [Scenarios and beta features](docs/scenarios.md): Projects, two assistants, PC and phone, private Git
- [Make BRAIN.md your own](examples/personalized-brain.md)
- [Features and roadmap](docs/roadmap.md) and [release notes](RELEASE_NOTES.md)
- For larger work: [the full layout](templates/brain/README.md), [a filled-in example](examples/sample-brain/README.md), [the working model](docs/working-model.md), [the protocol](docs/brain-protocol.md), [the architecture](docs/architecture.md) and [which files to attach](docs/linking-files.md)

**Preview limits.** This is v0.1, a kit of text files and prompts. It cannot restore chat text you did not save, sync copies or restart a frozen app. Your AI app and storage keep their own plans and limits. Keep your real files private and out of this repository. See [security and privacy](SECURITY.md).

## Free to use, better with your help

I built this system and it is free for you to use. Help me make it better: tell me what broke, what confused you or what you would change. See [how to contribute](CONTRIBUTING.md).

Use it at your own risk. It comes with no warranty, as the [Apache 2.0 license](LICENSE) explains. Keep your own backup of anything important.

Licensed under [Apache 2.0](LICENSE). See [NOTICE](NOTICE).
