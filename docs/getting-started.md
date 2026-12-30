# Full guide

New here? Do the [three steps in the README](../README.md#start-in-three-steps) first. This page picks up after your first save.

- [Set up your own Brain](#set-up-your-own-brain)
- [Choose one home](#choose-one-home)
- [Every day](#every-day)
- [Keep your documents organized](#keep-your-documents-organized)
- [Let it advise you](#let-it-advise-you)
- [Limits and good habits](#limits-and-good-habits)
- [All the prompts](#all-the-prompts)
- [Troubleshooting](#troubleshooting)

**How it works:** a chat forgets, but a file does not. A new chat reads your three files, works with you and saves what changed. The next chat that can open them starts from there.

| File | What it holds |
|---|---|
| [BRAIN.md](../starter/BRAIN.md) | The rules every assistant follows. This is why your prompts can be short. |
| [CURRENT.md](../starter/CURRENT.md) | Where you are now: goal, what is done, what is open, next action. |
| [BIZSPEC_INDEX.md](../starter/BIZSPEC_INDEX.md) | A list of your longer documents. A BizSpec is one document about one lasting topic, such as a project. |

## Set up your own Brain

1. **Keep My Brain in a private place,** outside the folder you downloaded. The download is only a template.
2. **Fill in the top of `BRAIN.md`.** Enter your name or alias, where the files live and the folder's path or link. The rules work as they are.
3. **Put your own work in `CURRENT.md`.** Replace the plant sale with your goal, what is done, one open question and one next action. Put today's date and a short phrase on the checkpoint line. Delete the last line, which says it is an example.

Leave `BIZSPEC_INDEX.md` alone for now. It fills up when you add documents.

## Choose one home

Your three files live in one place, called their home. Agentic Brain does not copy or sync files between homes, so pick one.

| Home | Choose it when | Made for |
|---|---|---|
| [Google Drive](#google-drive) | You use several apps | ChatGPT, Claude, Codex and Claude Code. Connect each app to Drive once. |
| [A folder on your PC or Mac](#local-folder) | You use one computer | Codex and Claude Code open it directly. In ChatGPT and Claude chats, attach the three files. |
| [Private Git (beta)](scenarios.md#private-git-beta) | You know Git and want version history | Codex and Claude Code |

**Not sure? Choose Google Drive.** It is the home that can reach the most apps. The phone apps are not tested yet.

To connect Drive:

| App | How |
|---|---|
| ChatGPT | Connect Google Drive in ChatGPT's settings. |
| Claude | **Customize → Connectors → Google Drive → Connect** |
| Codex | Open **Plugins**, search for Google Drive, install it and sign in. In the terminal, type `/plugins`. |
| Claude Code | Sign in with your Claude account. It then uses the connectors you added in Claude. Type `/mcp` to check. |

Connected does not always mean the app can save. Some connections only read, or cannot edit a file they did not create. Save a checkpoint in each app once and check the file in Drive. If the app cannot save, it gives you the text to paste in yourself.

**Why only one:** two copies drift apart, and then you do not know which one is right. If you need both, see [Keep a PC and Drive in sync](scenarios.md#keep-a-pc-and-drive-in-sync).

## Every day

**1. Start.** Open a new chat, give it your three files and paste:

```text
Read my Brain files. Where did we leave off, and what's next?
```

It tells you what is done, what is open and what comes next, and whether it reads your live files or copies. Check that it repeats your exact checkpoint line. If not, it has the wrong files.

**2. Work.** Type your task as you normally would. You do not need to explain the background again.

**3. Save.** Your progress does not save by itself. Before you leave, paste:

```text
Save a checkpoint. Show me the change first.
```

Read the new text and reply `Approved`. The next chat trusts this file, so a mistake here carries forward. If the assistant can edit your file, it saves, reopens it and confirms. If you attached copies, it gives you the full text. Paste that into your own `CURRENT.md` and save it.

**4. Continue anywhere.** Open a new chat in the same app or another one and go back to 1. Always give it the newest files.

**When to save:** after a decision, when you finish a step, before you switch apps and before you stop for the day. Your app may have its own built-in memory. That is separate and does not update your Brain files.

## Keep your documents organized

This is a main part of Agentic Brain. Your Brain can hold your own documents, such as a resume, a contract or a certificate. The assistant puts a copy in a fitting folder and lists it in a catalog. Later, any chat that can open your Brain can find it and answer from it.

```text
My Brain/
├── BRAIN.md            the rules
├── CURRENT.md          where you are now
├── BIZSPEC_INDEX.md    the catalog: your BizSpecs and "My documents"
├── BizSpecs/           one folder per lasting topic
├── Documents/          your own files
│   ├── Resume/
│   └── Certificates/
└── _System/Handoffs/   work passed between assistants
```

You start with only the three files. The folders are made when you first need them.

**1. Choose on or off.** The setting is one line at the top of `BRAIN.md`: `Auto-file my documents: off`.

| Setting | What happens when you add a document to a chat |
|---|---|
| **on** | It files a copy right away and tells you where it went. Turning it on is your standing yes for this. |
| **off** (the start setting) | It shows you the folder, file name and catalog line, and waits for your yes. |

To change it, edit that line yourself or paste:

```text
Read my Brain files. Turn auto-file my documents on.
```

**2. Add a document.** In a chat that has read your Brain files, attach the document and say what you want, for example:

```text
Here is our agreement with the garden. How much notice do we have to give to cancel?
```

> **Claude:** You have to give 14 days' notice.
>
> Auto-file is on, so I saved an unchanged copy. Folder: Documents/Plant sale/. File name: Garden agreement - 2027-02-10.pdf. I added one line under "My documents".

**Even when it is on, it asks first** if you may not want to keep the document, if it cannot tell where it belongs, if a similar one or the same name is already there, or before it replaces, moves or deletes anything. Checkpoints and all other changes still need your yes.

**With it off,** you can still file one document at a time:

```text
File this document in my Brain. Show me the folder, file name and catalog line first.
```

**3. Use it later.** In a new chat, paste:

```text
Read my Brain files. Find my resume. Which jobs have I had since 2020?
```

It opens only that document and tells you which file it used.

**What it needs, on or off:**

- The chat must have read your Brain files. A chat that has not read them does not know the setting.
- The app must be able to save files in your home. If it can only read, or you attached copies, nothing is filed. It should say so and give you the folder, file name and catalog line to add yourself.
- Some apps may save only the text of a document, not the original file. Open the first filed copy to check.

**Good to know:**

- If you drop a file into `Documents/` yourself, it is not in the catalog yet. Ask the assistant to add a line for it.
- When you have a newer version, say whether to keep the old one.
- The assistant reads a document to file it or answer from it, so its text goes to that AI provider. Leave out passwords and ID numbers.
- Some files are hard to read, such as scans and photos. Check important answers against the file.

## Let it advise you

The line `Advice: on` at the top of `BRAIN.md` lets the assistant give you a short tip when it would help:

| Tip | When |
|---|---|
| Save a checkpoint | You decided something important or finished a step |
| Start a new chat | The chat is long, or you change to a different main topic |
| Switch to another app or model | You are near a usage limit, the task needs something this app cannot do, or a second opinion would help |
| Tidy up | `CURRENT.md` is long, a topic needs its own BizSpec, or two files disagree |

> **You:** I have almost no messages left here today. I also have ChatGPT.
>
> **Claude:** I suggest you continue in ChatGPT. Nothing new was decided here, so there is nothing to save first. Attach your three files and paste this.

**It only advises.** You decide. It never switches, starts or saves anything because of a tip.

**It has limits.** An assistant usually cannot see your usage or how full the chat is, so some tips are guesses. Tell it when you get a limit notice.

For fewer tips, change the line to `Advice: off`, or paste:

```text
Read my Brain files. Turn advice off.
```

## Limits and good habits

A chat has limited space. Your files, your messages and the answers all share it. As files and chats grow, answers can get slower and miss details. The exact limit depends on the app and your plan.

| Habit | How |
|---|---|
| One main topic per chat | For a new topic, save a checkpoint and open a new chat. |
| One BizSpec per topic | If a BizSpec covers two topics, split it. |
| Keep `CURRENT.md` short | Keep only what is true now. Remove finished work that no longer matters. Move lasting details to a BizSpec. |
| Keep `BRAIN.md` short | Every new chat reads all of it. |
| Open only what the task needs | Name one BizSpec instead of attaching all of them. |
| Start fresh when a chat gets long | Save, open a new chat and continue from the checkpoint. |

**To tidy up, paste:**

```text
CURRENT.md is getting long. Suggest what to remove and what to move to a BizSpec. Show me the change first.
```

Read the suggestion with care. Keep a copy of the old file until you are sure nothing important is gone.

## Make it yours

You can leave the files as they are, or change them to fit you. You can also ask your agent to do it. **Paste:**

```text
Read my Brain files. Help me personalize BRAIN.md. Ask me up to five questions, one at a time. Keep the existing rules. Show me the change before you save.
```

> **ChatGPT:** Question 1. How do you like answers: short, or with the full reasoning?
>
> **You:** Short, answer first.
>
> **ChatGPT:** (after the last question) I would add these two sections to BRAIN.md: "About me" and "How I like answers". The rules stay the same. Approve?
>
> **You:** Approved.

If it only has copies of your files, it gives you the text and you save it yourself.

**Safe to change:** your details, tone, answer length, the role of each assistant and your own rules. **Keep:** the file names, the rule headings and the Permissions section. The short prompts depend on them.

The [personalized example](../examples/personalized-brain.md) shows the exact lines to change and a table of everything you can update.

## Do I need a Project?

No. Your Brain lives in your files. A Project only saves you from adding them to every chat.

| App | Without a Project | With a Project |
|---|---|---|
| ChatGPT | Give each new chat the three files, or [set it once](scenarios.md#set-it-once-in-chatgpt). | Add the three files once, then start your chats inside it. |
| Claude | Give each new chat the three files. | Add the three files once, then start your chats inside it. |
| Codex or Claude Code | Open the My Brain folder. Nothing to attach. | Not needed. |

If a Project holds uploaded copies, replace `CURRENT.md` there after each save. If you use both ChatGPT and Claude, you do not need a Project in each. Point both at the same files.

## All the prompts

| When | Paste this |
|---|---|
| Start a chat | `Read my Brain files. Where did we leave off, and what's next?` |
| Save | `Save a checkpoint. Show me the change first.` |
| Tidy up a long file | `CURRENT.md is getting long. Suggest what to remove and what to move to a BizSpec. Show me the change first.` |
| Start a lasting topic | `Create a BizSpec for: [topic]. Ask me about anything unclear.` |
| Let it file documents by itself | `Read my Brain files. Turn auto-file my documents on.` |
| Stop that | `Read my Brain files. Turn auto-file my documents off.` |
| Stop the tips | `Read my Brain files. Turn advice off.` |
| Keep one document | `File this document in my Brain. Show me the folder, file name and catalog line first.` |
| Use it later | `Read my Brain files. Find my [document]. [your question]` |
| Hand work over | `Hand this to [assistant] as [role], read-only. Task: [task].` |
| Pick it up in the other app | `You are the [role]. Pick up handoff [ID].` |
| Bring the answer back | `Here is the answer to [ID]. Store it, then show me the fix.` |
| Change how it works for you | `Update BRAIN.md: [your change]. Show me the change first.` |

These rely on the rules in `BRAIN.md`, so the assistant must be able to read that file. If your `BRAIN.md` is older and has no "Save a checkpoint", "File my documents" or "Give me advice" section, copy the new sections from the [starter](../starter/BRAIN.md).

**Longer prompts.** Use these with the [full folder layout](../templates/brain/README.md). They do not need the rules in `BRAIN.md`.

| When you want to | Prompt |
|---|---|
| Load the Brain in a chat | [activate.md](../prompts/activate.md) |
| Start a document for a lasting topic | [create-bizspec.md](../prompts/create-bizspec.md) |
| Save something durable | [remember.md](../prompts/remember.md) |
| Hand work to another agent | [create-handoff.md](../prompts/create-handoff.md) |
| Receive a handoff | [receive-handoff.md](../prompts/receive-handoff.md) |
| Return a handoff | [return-handoff.md](../prompts/return-handoff.md) |
| Find which past sessions contributed | [recover-session.md](../prompts/recover-session.md) |
| Continue from another account or model | [switch-account.md](../prompts/switch-account.md) |

## Google Drive

This route uses a regular Google Drive folder. You do not need a Google Cloud project or the gcloud CLI.

1. Set the storage in your copy of `BRAIN.md` to Google Drive and the location to the intended folder path. In Drive, upload **My Brain** as a folder to a private location. Check who can access the parent folder before uploading.
2. Confirm all three files appear once. Open them to check their contents. If your assistant can read only native Google Docs, create one Google Doc per file, keep its exact name and paste the text. Use a single active set of files. Our tests that saved from ChatGPT and Claude used Google Docs.
3. In ChatGPT or Claude, use the Drive connection if available to select the three files. You can also give a connected assistant their private links. A link alone does not grant access. Avoid public sharing.
4. If the assistant cannot open them, download the three current files and attach them to the chat. Treat those as snapshots. If sharing data with the provider is restricted, stay with an approved local tool.
5. Run the [test](#test-it-any-time). For Markdown files, edit the local copy and replace the existing file in Drive. Reopen it and confirm the new phrase. For native Docs, edit the existing document directly. Do not create a duplicate with the same name.

**A successful Drive test** reads the updated checkpoint from the existing Drive file. A re-uploaded snapshot tests manual recovery only.

## Local folder

1. Keep **My Brain** in a private location you control, outside the starter repository. Set `BRAIN.md` to local storage and enter the folder path.
2. Open that folder in a file-aware assistant with read access. If you use a browser chat, attach the three files. Attaching them sends copies to the provider. A path pasted into a web chat does not grant disk access.
3. Use a plain-text editor to save changes in the original files. Check the file after saving. With uploads, attach the updated copies to each new chat.
4. Run the [test](#test-it-any-time). Keep a separate private backup if losing the device would lose the work.

**A successful local test** reads the latest on-disk file. No Git installation is needed.

## Test it any time

This checks that a new chat reads your saved files instead of guessing. Use a fresh copy of the [starter](../starter/) with its made-up plant sale.

1. Give a new chat the three files and paste the [start prompt](#every-day). It should say that the next action is to decide how buyers will pay.
2. In the same chat, paste:

```text
We will take cash and cards. Next, ask the growers for their plant lists. Save a checkpoint. Show me the change first.
```

3. Approve and save the new `CURRENT.md`. Reopen it to check. Then change the phrase on its checkpoint line to one of your own, and do not type that phrase in any chat.
4. Give another new chat the saved files and paste the start prompt again.

**Pass** means the answer includes your exact phrase and the plant lists. If the phrase is missing, the chat has an older copy. Keep both versions and check which file is the real one.

## Troubleshooting

| Symptom | What to do |
|---|---|
| The first answer describes this repository | Select only the three files in your own My Brain folder. |
| The new chat reports the old phrase | Check the folder, branch, duplicate filenames and attachment dates. Reopen the source and refresh access. |
| The assistant can read but cannot save | Ask for the exact replacement text. Save it yourself and reopen it. |
| The app freezes during a save | Reopen the destination first. If the change exists, resume from it. If the outcome is unknown, keep the draft and compare versions before trying again. |
| The assistant opens the wrong `CURRENT.md` | Drive may hold more than one file with that name. Give links to your three files instead of names, or keep a unique folder name. |
| Drive and local copies disagree | Preserve both. Compare their contents and decide which change to keep in the primary copy. |

When you need more structure, use the [full folder layout](../templates/brain/README.md), the [setup prompt](../prompts/setup.md) and the [handoff protocol](brain-protocol.md). Keep the same three starting files.
