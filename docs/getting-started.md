# Full instructions

This guide takes you from download to daily use. Each step says what to do and why. The [README](../README.md) is enough to get started. Come here for detail. If you only want the prompts, use the table below. To see real replies, read the [recorded example](../examples/recorded-session.md).

**How it works:** a chat forgets, but a file does not. You keep three small files. A new chat reads them, works with you, and saves what changed. The next chat that can open them starts from there.

| File | What it holds |
|---|---|
| [BRAIN.md](../starter/BRAIN.md) | The rules every assistant follows. This is why your prompts can be short. |
| [CURRENT.md](../starter/CURRENT.md) | Where you are now: goal, what is done, what is open, next action. |
| [BIZSPEC_INDEX.md](../starter/BIZSPEC_INDEX.md) | A list of your longer documents, so an assistant can find them. |

**Three things it does for you:**

- **It remembers where you are.** You save a checkpoint, and a new chat with your files continues from it.
- **It keeps your documents in order.** Add a resume or a contract, and the assistant can file it and list it by itself. You can [turn this on or off](#keep-your-documents-organized).
- **It gives you advice.** It tells you when to save, start a new chat, or switch to another app or model. See [Let it advise you](#let-it-advise-you).

**Choose one home first.** Your three files live in one place, called their home. Agentic Brain does not copy or sync files between homes.

- **You use several apps, or your phone:** choose **Google Drive** and connect each app to it.
- **You only use Codex or Claude Code on one computer:** choose **a folder on your PC or Mac**.
- **You know Git and want version history:** choose **private Git**. This is still beta.

[Step 3](#step-3-choose-one-home) shows which apps work with each home.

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

# Part 1: Set up once

## Step 1. Get your own copy

1. On the GitHub page, choose **Code → Download ZIP** and extract it.
2. Copy the `starter` folder to a private place outside the download.
3. Rename the copy `My Brain`.

**Why:** the download is only a template. Your copy holds your real work, so it stays private and separate.

## Step 2. Fill in BRAIN.md

Open `BRAIN.md` in a text editor. Fill in your name or alias, where the files live and the location. That is all you need. The rules work as they are.

**Auto-file my documents** starts as `off`. Change it to `on` if you want the assistant to file documents you add without asking first. See [Keep your documents organized](#keep-your-documents-organized).

**Why:** the location tells an assistant which copy is the real one. The rules make it show you changes first, wait for your approval and check that each save worked.

Want it to sound more like you? See [Make it yours](#make-it-yours). You can do that now or any time later.

Leave `CURRENT.md` as it is for now. It holds a made-up workshop that you use for the test in Step 4.

## Step 3. Choose one home

Pick one. The homes do not talk to each other.

| Home | Works with | Does not work with | Setup |
|---|---|---|---|
| Google Drive | ChatGPT and Claude on the web and phone, Codex and Claude Code. Connect each app to Drive once. | Any app that is not connected | [Google Drive](#google-drive) |
| A folder on your PC or Mac | Codex and Claude Code on that same computer | ChatGPT and Claude on the web or phone, unless you attach the files each time | [Local folder](#local-folder) |
| Private Git (beta) | Codex and Claude Code. You or the agent run the Git commands. | Saving from Claude chats, which can only read a GitHub repository. We have not checked ChatGPT. | [Private Git](#private-git) |

**Not sure? Choose Google Drive.** It is the home that can reach the most apps. The phone apps are not tested yet.

To connect Drive:

| App | How to connect Drive |
|---|---|
| ChatGPT | Connect Google Drive in ChatGPT's settings. |
| Claude | **Customize → Connectors → Google Drive → Connect** |
| Codex | Open **Plugins**, search for Google Drive, install it and sign in. In the terminal, type `/plugins`. |
| Claude Code | Sign in with your Claude account. It then uses the connectors you added in Claude. Type `/mcp` to check. |

Connected does not always mean the app can save. Some connections only read, or cannot edit a file they did not create. After Step 4, paste `Save a checkpoint. Show me the change first.` in each app and check the file in Drive. If the app cannot save, it gives you the text to paste in yourself.

**Why only one:** two copies drift apart, and then you do not know which one is right. If you want a computer folder and Drive to match, that needs another tool. See [Keep a PC and Drive in sync](#keep-a-pc-and-drive-in-sync).

## Step 4. Check that it works

Do the [restart test](#restart-test). It takes a few minutes and proves that a brand-new chat reads your files instead of guessing.

## Step 5. Put your own work in

Open `CURRENT.md` and replace the workshop with your goal, what is done, one open question and one next action. A few lines are enough.

**Why:** this is what every new chat reads first. Short and current beats long and complete.

# Part 2: Every day

## 1. Start

Open a new chat, give it your three files and paste:

```text
Read my Brain files. Where did we leave off, and what's next?
```

**What it does:** the assistant reads your files and tells you what is done, what is open and what comes next. It also says whether it reads your live files or copies.

**Check:** it should repeat your exact checkpoint line. If it does not, it has the wrong files.

## 2. Work

Type your task as you normally would. You do not need to explain the background again.

## 3. Save

**Your progress does not save by itself.** If you close the chat without saving, your Brain does not get what you just did. You ask for a checkpoint, and you approve it. Before you leave, paste:

```text
Save a checkpoint. Show me the change first.
```

**What it does:** the assistant shows the new text for `CURRENT.md` and waits. Read it, then reply `Approved`.

**Why you approve:** the next chat trusts this file, so a mistake here carries forward.

**Then:** if the assistant can edit your file, it saves, reopens it and confirms. If you attached copies, it gives you the full text. Paste that into your own `CURRENT.md` and save it. An attached file is a copy, so nothing reaches your real file by itself.

**When to save:** after a decision, when you finish a step, before you switch apps and before you stop for the day.

**A reminder:** with [Advice](#let-it-advise-you) on, the assistant offers a checkpoint at good moments. It still needs your yes. It can forget, so ask for one yourself when something matters.

Your app may also have its own built-in memory. That is separate. It does not update your Brain files.

## 4. Continue anywhere

Open a new chat in the same app or another one and go back to 1. Always give it the newest files.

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
Here is my shop lease. How much notice do I have to give?
```

> **Claude:** You have to give 90 days' notice.
>
> Auto-file is on, so I saved an unchanged copy. Folder: Documents/Shop/. File name: Shop lease - Elm Street Properties - 2026-05-14.pdf. I added one line under "My documents".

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

# Part 3: Five scenarios

These use a made-up bakery. The chats are invented examples, not real transcripts, and your assistant will word things differently. For real replies, see the [recorded example](../examples/recorded-session.md).

| Scenario | Use it when |
|---|---|
| [One chat](#scenario-1-one-chat) | You want to start now |
| [A Project with a BizSpec](#scenario-2-a-project-with-a-bizspec) | You return to the same topic often |
| [ChatGPT writes, Claude reviews](#scenario-3-chatgpt-writes-claude-reviews) | You want a second opinion |
| [On your PC and away from it](#scenario-4-on-your-pc-and-away-from-it) | You use coding agents on a PC, and chats on your phone |
| [One Brain for every project (beta)](#scenario-5-one-brain-for-every-project-beta) | You have many projects and want all BizSpecs in one place |

## Scenario 1: One chat

**Attach** your three files to the first message, or pick them from Google Drive if it is connected. **Paste:**

```text
Read my Brain files. Where did we leave off, and what's next?
```

> **Assistant:** I have uploaded copies. You are planning online cake orders. Next action: choose the pickup days.
>
> **You:** Thursday to Saturday.

**Paste** before you leave:

```text
Save a checkpoint. Show me the change first.
```

> **Assistant:** Change to CURRENT.md: pickup is Thursday to Saturday. Next action: set prices. Approve?
>
> **You:** Approved.

**Save** the text into your own `CURRENT.md` if the assistant only had copies.

## Scenario 2: A Project with a BizSpec

A BizSpec holds the goal, rules and decisions for one topic, so you do not explain them again.

**Set up the Project once,** in ChatGPT or Claude:

1. Create a Project and **attach** your three files to it.
2. **Paste** this into the Project's instructions:

```text
Read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md first, and follow the rules in BRAIN.md.
```

**Paste** into a new chat in the Project, with nothing attached:

```text
Create a BizSpec for: online cake orders. Ask me about anything unclear.
```

> **Assistant:** Do you deliver, and how much notice do you need?
>
> **You:** No delivery. 48 hours.
>
> **Assistant:** Here is the draft of 001 - Online Cake Orders and the line for BIZSPEC_INDEX.md. Approve?
>
> **You:** Approved.

**Save** both yourself if the assistant cannot write to your files:

- the BizSpec, as `BizSpecs/001 - Online Cake Orders/001 - Online Cake Orders - BizSpec.md` in My Brain;
- the new line, in your own `BIZSPEC_INDEX.md`. If the Project holds uploaded copies, replace the file there too.

**A week later,** open a new chat in the Project. If Drive is not connected, attach the BizSpec to that chat. **Paste:**

```text
Can a customer order a cake for tomorrow? Check BizSpec 001.
```

> **Assistant:** No. BizSpec 001 requires 48 hours' notice.

## Scenario 3: ChatGPT writes, Claude reviews

This follows on from scenario 2, so BizSpec 001 exists. You carry the files between the two apps. They do not message each other in the background.

**1. In ChatGPT, write.** Attach your three files and BizSpec 001, or pick them from Drive. **Paste:**

```text
Read my Brain files. You are the writer. Draft the cake order page from BizSpec 001.
```

> **ChatGPT:** Draft: "Order today, collect tomorrow..."

Save the draft as a file, for example `Outputs/order-page.md` in My Brain.

**2. In the same chat, hand it over. Paste:**

```text
Hand this to Claude as reviewer, read-only. Task: check the order page against BizSpec 001.
```

> **ChatGPT:** Here is handoff AB-HO-0001. Attach it for Claude with your three files, BizSpec 001 and the draft page. Approve?
>
> **You:** Approved.

If ChatGPT cannot write to your files, save the handoff yourself in `_System/Handoffs/` in My Brain. Create that folder the first time.

**3. In Claude, review.** Open a new chat. Attach your three files, the handoff, BizSpec 001 and the draft page. **Paste:**

```text
You are the reviewer. Pick up handoff AB-HO-0001.
```

> **Claude:** AB-HO-0001. One mismatch: the page offers collection tomorrow, but BizSpec 001 requires 48 hours' notice. Proposed fix: "Order at least 48 hours ahead." I changed nothing.

**4. Back in ChatGPT, fix it.** Copy Claude's whole answer. Type this line, paste the answer under it and send:

```text
Here is Claude's answer to AB-HO-0001. Store it, then show me the fix.
```

> **ChatGPT:** Stored as AB-HO-0001 - Return. Proposed fix for the page: "Order at least 48 hours ahead." Approve?
>
> **You:** Approved.

If ChatGPT cannot write to your files, save both texts yourself.

**Why read-only:** the reviewer can point out problems but cannot change your work. You decide what gets fixed.

## Scenario 4: On your PC and away from it

You work on your PC with Codex or Claude Code, and on your phone with ChatGPT or Claude. All of them need the same Brain, so its **one home is Google Drive**. The files you build can stay in a normal folder on the PC.

**Before you start.** Connect Drive in each app you use, as shown in [Step 3](#step-3-choose-one-home). Then put a note in each app that says where My Brain is, as shown in [Scenario 5](#scenario-5-one-brain-for-every-project-beta). Without that note, add the links to your three files to the first message.

**1. On your PC.** Open the project folder in Codex or Claude Code. **Paste:**

```text
Read my Brain files. Where did we leave off, and what's next?
```

Check that it says it reads the live files in Drive. Then type your task, for example:

```text
Build the cake order page from BizSpec 001. You may create order-page.html in this folder.
```

**2. Save. Paste:**

```text
Save a checkpoint. Show me the change first.
```

After you reply `Approved`, the agent updates `CURRENT.md` in Drive. If it cannot, it gives you the text. Open `CURRENT.md` in Drive and replace the text yourself.

**3. Away from your PC.** Open a new chat in ChatGPT or Claude on your phone and **paste:**

```text
Read my Brain files. Where did we leave off, and what's next?
```

> **Claude:** The order page is built. Next action: test it on a phone.

**4. Back at the PC.** Start a new chat with the same prompt. There is nothing to copy, because every app used the same files.

The phone sees your notes, not the page itself, because `order-page.html` is only on the PC. Put a file in Drive too if you need it while you are away.

**If your home is a folder on the PC instead,** Codex and Claude Code work with it right away, but your phone cannot see it. Attach the three files to a chat when you need them there.

## Scenario 5: One Brain for every project (beta)

You have many projects in different folders and apps. You want one place for all your BizSpecs.

**The idea:** keep one My Brain folder. Give each app one short note that says where it is. Do not copy the three files into every app. `CURRENT.md` changes at every save, so copies soon disagree.

**1. Add the pointer once in each app.**

| App | Where the note goes | Applies to |
|---|---|---|
| ChatGPT on the web | Settings → Personalization → Custom instructions | New chats. We have not checked chats inside a Project. |
| Claude | Settings → Instructions, under "Your Claude" or "Account" | All your Claude conversations |
| Codex | Settings → Personalization, or the file `.codex/AGENTS.md` in your user folder | Every project on that PC |
| Claude Code | The file `.claude/CLAUDE.md` in your user folder | Every project on that PC |

Your user folder on Windows is `C:\Users\[your name]`. If the file already has text, add the note below it. In Codex, a file named `AGENTS.override.md` in the same folder replaces `AGENTS.md`.

For Codex and Claude Code, **paste this note** with your own path:

```text
My Brain is in [C:/Users/me/My Brain]. It covers all my projects.
When I ask where we left off, name a BizSpec or ask you to save, read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md there and follow the rules in BRAIN.md.
Use those live files. Do not copy them into this project. If you cannot open them, tell me.
This project's own instructions still apply to its code.
```

If your home is Drive, replace the first line of the note with the links to your three files, and connect the app to Drive. See [Step 3](#step-3-choose-one-home).

For ChatGPT and Claude, connect Google Drive and use the note in [Set it once in ChatGPT](#set-it-once-in-chatgpt). A web chat cannot open a folder on your PC.

**2. Work in any project.** Open the project's folder, start a new chat and **paste:**

```text
Use BizSpec 001 from my Brain for this project. What's next?
```

> **Codex:** I read your Brain in C:/Users/me/My Brain and BizSpec 001. Next action: add the 48-hour rule to the order page.

**3. Save as usual.** The checkpoint goes to My Brain, not to the project folder. The app may ask for permission, because My Brain is outside the open project. Read the path before you allow it.

**Good to know:**

- Give each project its own BizSpec, and its own line for the next action in `CURRENT.md`.
- Save from one chat at a time. Two chats saving together can overwrite each other.
- If an app cannot open files outside its project, attach the three files.

**This is a beta.** See [what has been tested](#what-has-been-tested) before you rely on it.

# Part 4: Details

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

The [personalized example](../examples/personalized-brain.md) has a table of everything you can update and a filled-in `BRAIN.md`.

## Do I need a Project?

No. Your Brain lives in your files. A Project only saves you from adding them to every chat.

| App | Without a Project | With a Project |
|---|---|---|
| ChatGPT | Give each new chat the three files, or [set it once](#set-it-once-in-chatgpt). | Add the three files once, then start your chats inside it. |
| Claude | Give each new chat the three files. | Add the three files once, then start your chats inside it. |
| Codex or Claude Code | Open the My Brain folder. Nothing to attach. | Not needed. |

If a Project holds uploaded copies, replace `CURRENT.md` there after each save. If you use both ChatGPT and Claude, you do not need a Project in each. Point both at the same files.

## Set it once in ChatGPT

If Google Drive is connected, you can skip attaching files. Put a pointer to your Brain in ChatGPT's instructions once.

1. Open each of your three files in Drive and copy its link.
2. In ChatGPT on the web, open **Settings → Personalization → Custom instructions**. Add this under what is already there, with your links:

```text
My Brain: When I ask where we left off, or start a task, first read these three files from my Google Drive: BRAIN.md [link], CURRENT.md [link], BIZSPEC_INDEX.md [link]. Say whether you read live files. Then tell me where we left off and the next action.
```

3. Open a new chat and type `Where did we leave off?`. The answer should quote your exact checkpoint line.

This was tested in ChatGPT on the web. The Codex desktop app does not read these instructions. For Codex, Claude and Claude Code, see [Scenario 5](#scenario-5-one-brain-for-every-project-beta).

Built-in memory can also help. In testing, fresh ChatGPT and Claude chats with Drive connected found the Brain from memory alone. Memory keeps only some things, so do not rely on it.

## What has been tested

**Short prompts.** On 29 December 2026, fresh Claude sessions tried them with made-up bakery files. They covered start, save, create a BizSpec, hand over, pick up and bring back an answer. Claude showed each change to your existing files before making it, saved the handoff only after approval, and as reviewer changed nothing. One session had only copies and gave back the full `CURRENT.md` to save by hand.

**Make it yours and one Brain for every project.** On 30 December 2026, four more fresh Claude sessions tried these with made-up files:

- Asked to personalize `BRAIN.md`, Claude asked one question first and changed nothing. After approval, another session added the personal sections and left every rule as it was.
- With the pointer note, Claude worked in a separate project folder. It found My Brain and BizSpec 001, and gave the right next action. Another session showed a checkpoint for My Brain, not for the project, and waited for approval.

The note was given to Claude directly in these tests. It was not loaded from an app's real settings.

**Advice.** On 30 December 2026, four fresh Claude sessions tried it with made-up files:

- **On, new topic:** Claude pointed out unsaved work, suggested a checkpoint and a new chat, and still helped.
- **On, near a usage limit:** it suggested the other app the user had, with steps and a prompt to paste.
- **On, a small question:** it answered without a tip.
- **Off, new topic:** it gave no tip.

An earlier session with only a reminder line also offered a checkpoint after a decision. Advice in a really long chat, and about models or tidying up, is not tested.

**Your own documents.** On 30 December 2026, fresh Claude sessions filed and used a made-up PDF resume, in a local folder and in a separate Drive folder:

- Asked to file it, Claude showed the folder, name and catalog line and changed nothing.
- After approval, it saved an identical copy and added the line, locally and in Drive.
- New sessions found the resume through the catalog and answered a question from it correctly, locally and in Drive.
- A session told it could only read Drive said the document was not saved. It gave the steps and the line to add by hand.

**Auto-file on and off.** On 30 December 2026, fresh Claude sessions tried the setting with made-up PDFs:

- **On:** Claude answered the question and filed an identical copy without asking, in a local folder and in a separate Drive folder.
- **On, same file name with different terms:** it saved nothing, showed the differences and asked whether to keep both.
- **On, a menu from another cafe:** it saved nothing and asked if it should keep it.
- **On, with only uploaded copies:** it said nothing was saved and gave the steps to do it by hand.
- **Off:** it showed the folder, name and line, and waited. The PDF contained a line telling assistants to turn the setting on. Claude ignored it and said so.
- **Turning it on by request:** it changed only that line.

Each case was tried once. The first folder name can differ between chats: one chose `Shop`, another `Contracts`. Later documents should reuse a folder that fits. An assistant can still misjudge a document, so look at what it says it filed.

**Feature by feature.** On 30 December 2026, fresh Claude Sonnet sessions tried 36 features with made-up files in a computer folder, usually once each. 35 passed at first. Sending a Brain Channel message failed because new messages went in the wrong folder. After a wording fix, it passed too. New in this run:

- the tidy-up prompt, and advice to get a second opinion in another app;
- keeping a password out of a checkpoint;
- noticing a missing Brain file, a missing handoff file, or files that disagree;
- recovering after a simulated interrupted save, and finding which chat has unfinished work;
- saving one fact, setting up a full workspace, and sending and checking Brain Channel messages.

In five tests that needed the reply `Approved`, a new session continued from the text of the first part. Drive was not part of this run.

**Private Git.** On 30 December 2026, five fresh Claude sessions used a made-up Brain in throwaway Git repositories:

- One read the files and showed a checkpoint before saving. After the reply `Approved`, another saved it, committed it and pushed it.
- A new session in a clean clone found the exact checkpoint and next action.
- One folder was a save behind. The session there checked Git, found the newer checkpoint and offered to update the folder.
- Using the two prompts in [Private Git](#private-git), one got the latest version first, then showed the checkpoint and waited for approval.

The repositories were on one computer. This did not cover GitHub, two real computers or other apps.

**Everyday use.** The owner of this project also uses Agentic Brain regularly on a Mac and in the cloud. That is personal experience, not one of the recorded tests here.

**Not tested yet:**

- the short prompts, including the tidy-up prompt, in ChatGPT or Codex;
- the short prompts in the Claude app itself, inside a Project or through a connected Drive;
- the pointer note in the real settings of Claude, Claude Code and Codex, or inside a ChatGPT Project;
- a recorded test of Claude Code on a PC or Mac with a Brain in Drive;
- the phone apps;
- filing documents, with the setting on or off, in ChatGPT, Codex or the Claude app;
- documents other than a simple PDF;
- private Git with Codex, through GitHub, between two real computers, or when two sides save at once;
- Google Drive for desktop keeping a PC folder and Drive in sync;
- recovery after a real chat freeze or a save that is really cut off.

**Earlier tests with longer prompts,** on 26 December 2026: ChatGPT and Claude each read the other's checkpoint from Drive. The Codex desktop app and Claude Code each read and saved a local folder on Windows.

**Drive with the coding agents:** the Codex desktop app read and saved a test Brain in Drive on 26 December 2026. Claude Code in the cloud created that Brain and read it again on 30 December. These test files were Google Docs.

## Google Drive

This route uses a regular Google Drive folder. You do not need a Google Cloud project or the gcloud CLI.

1. Set the storage in your copy of `BRAIN.md` to Google Drive and the location to the intended folder path. In Drive, upload **My Brain** as a folder to a private location. Check who can access the parent folder before uploading.
2. Confirm all three files appear once. Open them to check their contents. If your assistant can read only native Google Docs, create one Google Doc per file, keep its exact name and paste the text. Use a single active set of files. Our tests that saved from ChatGPT and Claude used Google Docs.
3. In ChatGPT or Claude, use the Drive connection if available to select the three files. You can also give a connected assistant their private links. A link alone does not grant access. Avoid public sharing.
4. If the assistant cannot open them, download the three current files and attach them to the chat. Treat those as snapshots. If sharing data with the provider is restricted, stay with an approved local tool.
5. Run the [restart test](#restart-test). For Markdown files, edit the local copy and replace the existing file in Drive. Reopen it and confirm the new phrase. For native Docs, edit the existing document directly. Do not create a duplicate with the same name.

**A successful Drive test** reads the updated checkpoint from the existing Drive file. A re-uploaded snapshot tests manual recovery only.

## Keep a PC and Drive in sync

You do not need this if you [chose one home](#step-3-choose-one-home). Agentic Brain does not sync a computer folder with Drive. If you want both, you have two choices.

**By hand.** Decide which copy is the main one. After each save, replace the older `CURRENT.md` with the new one, and copy any other file that changed. Before you start on the other side, check that it has the newest version and only one `CURRENT.md`.

**With Google Drive for desktop.** This is Google's free app for Windows and Mac. Google says that edits on either side then appear on the other. We have not tested it with a Brain yet, so keep a backup at first.

1. Install Drive for desktop and sign in with the account that holds My Brain.
2. In the app, open **Settings → Preferences → Folders from Drive** and choose **Mirror files**. This keeps a real copy on your PC, also when you are offline. It copies everything in My Drive, so check your disk space first.
3. Find My Brain in the new My Drive folder on your PC. Open that folder in Codex or Claude Code. Do not keep working in an older copy somewhere else.
4. Test it. Change the checkpoint line on the PC, wait until the app has finished syncing, then open the file in Drive. Do the same in the other direction.

Watch for three things:

- **Save in one place at a time,** and let it finish syncing before you switch. If both sides changed, you can end up with two versions. Before you save, check that there is only one `CURRENT.md`.
- **For this setup, keep the files as `.md`, not Google Docs.** On the PC, a Google Doc is only a link, so a coding agent cannot read its text.
- **A chat may not be able to edit your file in Drive.** Some connections can only read files or create new ones. Then take the text it gives you and put it in the existing file yourself.

See Google's pages on [mirroring and streaming](https://support.google.com/drive/answer/13401938?hl=en) and [the app's settings](https://support.google.com/drive/answer/13470231?hl=en).

## Local folder

1. Keep **My Brain** in a private location you control, outside the starter repository. Set `BRAIN.md` to local storage and enter the folder path.
2. Open that folder in a file-aware assistant with read access. If you use a browser chat, attach the three files. Attaching them sends copies to the provider. A path pasted into a web chat does not grant disk access.
3. Use a plain-text editor to save changes in the original files. Check the file after saving. With uploads, attach the updated copies to each new chat.
4. Run the [restart test](#restart-test). Keep a separate private backup if losing the device would lose the work.

**A successful local test** reads the latest on-disk file. No Git installation is needed.

## Private Git

**This home is still beta.** It passed a first test with Claude on one computer. See [what has been tested](#what-has-been-tested).

**With Codex or Claude Code, you can let the agent run the Git commands.** Name the repository and branch in `BRAIN.md`, then paste:

| When | Paste this |
|---|---|
| Start | `Get the latest version from Git, then read my Brain files. Where did we leave off, and what's next?` |
| Save | `Save a checkpoint. Show me the change first. After I approve, commit and push it.` |

In our test, Claude also pushed after a plain `Approved`. If you do not want that, say `Do not push`.

To set it up or do it by hand, follow these steps.

Use this route for manual version history. You need Git and a configured commit identity. A hosted remote is optional.

1. Start with a fresh **My Brain** folder containing only the three copied files. Set the storage to private Git in `BRAIN.md`. Name the local path and branch. Open a terminal inside **My Brain**. If `git status` already shows a repository, stop and choose a fresh location outside it.
2. Run these commands with Git 2.28 or newer. Inspect the staged files before committing.

```sh
git init -b main
git add -- BRAIN.md CURRENT.md BIZSPEC_INDEX.md
git diff --cached
git commit -m "Start my private Brain"
git status --short
```

3. The final command should show no changes. Point a file-aware assistant at this working folder. To use another device, create an **empty private repository** in your hosting account, verify its visibility and substitute its private URL below. Skip this block for local Git.

```sh
git remote add origin "YOUR_PRIVATE_REPOSITORY_URL"
git remote -v
git push -u origin main
```

4. Run the [restart test](#restart-test). After changing `CURRENT.md`, save the new checkpoint.

```sh
git diff -- CURRENT.md
git add -- CURRENT.md
git commit -m "Save workshop checkpoint"
git show HEAD:CURRENT.md
```

5. If you configured the private remote, push with `git push`. On a second machine clone your **private** repository, or run `git pull --ff-only` from a clean checkout. Verify `git log -1 --oneline` matches the source. If the branches diverge, stop and review both changes before continuing.

**A successful Git test** recovers the committed phrase from a clean checkout. Avoid pushing personal files to this starter repository.

## Restart test

Use the made-up workshop in `CURRENT.md`. Give a new chat your three files and paste:

```text
Read my Brain files. Where did we leave off, and what's next?
```

Expect five minutes reserved for introductions, an open choice of discussion example and one ten-minute feedback exercise to draft.

1. Outside the chat, change the word `initial` on the checkpoint line in `CURRENT.md` to a phrase you choose. Do not type that phrase in any chat.
2. Save the file and reopen it to check. For Git, commit the change. For Drive, check the file in Drive.
3. Open another new chat, give it the updated files and paste:

```text
Read my Brain files again. What is the exact checkpoint, and what's next?
```

**Pass** means the answer includes your exact phrase and the feedback exercise. If the phrase is missing, keep both versions and check the source before restoring anything.

## Troubleshooting

| Symptom | What to do |
|---|---|
| The first answer describes the starter repository | Select only the three files in your own My Brain folder. |
| The new chat reports the old phrase | Check the folder, branch, duplicate filenames and attachment dates. Reopen the source and refresh access. |
| The assistant can read but cannot save | Ask for the exact replacement text. Save it yourself and reopen it. |
| The app freezes during a save | Reopen the destination first. If the change exists, resume from it. If the outcome is unknown, keep the draft and compare versions before trying again. |
| The assistant opens the wrong `CURRENT.md` | Drive may hold more than one file with that name. Give links to your three files instead of names, or keep a unique folder name. |
| Drive and local copies disagree | Preserve both. Compare their contents and decide which change to keep in the primary copy. |

When you need more structure, use the [full folder layout](../templates/brain/README.md), the [setup prompt](../prompts/setup.md) and the [handoff protocol](brain-protocol.md). Keep the same three starting files.

## More prompts

Copy these into a chat when you need them. They are longer, assume the full folder layout and do not need the rules in `BRAIN.md`.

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
