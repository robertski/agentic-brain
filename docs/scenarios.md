# Scenarios and beta features

Four ways to use your Brain, then the parts that are still beta. If you have not saved a checkpoint yet, do the [three steps in the README](../README.md#start-in-three-steps) first.

| Page section | Use it when |
|---|---|
| [One chat](#scenario-1-one-chat) | You want the simplest way |
| [A Project with a BizSpec](#scenario-2-a-project-with-a-bizspec) | You return to the same topic often |
| [ChatGPT writes, Claude reviews](#scenario-3-chatgpt-writes-claude-reviews) | You want a second opinion |
| [On your PC and away from it](#scenario-4-on-your-pc-and-away-from-it) | You use coding agents on a PC, and chats on your phone |
| [Set it once in ChatGPT](#set-it-once-in-chatgpt) | You do not want to attach files in ChatGPT |
| [One Brain for every project (beta)](#one-brain-for-every-project-beta) | You have many projects and want all BizSpecs in one place |
| [Private Git (beta)](#private-git-beta) | You want version history |
| [Keep a PC and Drive in sync](#keep-a-pc-and-drive-in-sync) | You need the files in both places |

The chats in the scenarios are invented examples about the made-up plant sale. Your assistant will word things differently. For real replies, see the [recorded example](../examples/recorded-session.md).

## Scenario 1: One chat

**Attach** your three files to the first message, or pick them from Google Drive if it is connected. **Paste:**

```text
Read my Brain files. Where did we leave off, and what's next?
```

> **Assistant:** I have uploaded copies. You are planning a plant sale. Next action: decide how buyers will pay.
>
> **You:** Cash and cards. Next, ask the growers for their plant lists.

**Paste** before you leave:

```text
Save a checkpoint. Show me the change first.
```

> **Assistant:** Change to CURRENT.md: payment is cash and cards. Next action: ask the growers for their plant lists. Approve?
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
Create a BizSpec for: the plant sale. Ask me about anything unclear.
```

> **Assistant:** What does a pot cost, and when do growers drop off their plants?
>
> **You:** 3 dollars. Drop-off is Friday 16 April, until noon.
>
> **Assistant:** Here is the draft of 001 - Plant Sale and the line for BIZSPEC_INDEX.md. Approve?
>
> **You:** Approved.

**Save** both yourself if the assistant cannot write to your files:

- the BizSpec, as `BizSpecs/001 - Plant Sale/001 - Plant Sale - BizSpec.md` in My Brain;
- the new line, in your own `BIZSPEC_INDEX.md`. If the Project holds uploaded copies, replace the file there too.

**A week later,** open a new chat in the Project. If Drive is not connected, attach the BizSpec to that chat. **Paste:**

```text
Can a grower bring plants on Saturday morning? Check BizSpec 001.
```

> **Assistant:** No. BizSpec 001 says drop-off ends on Friday 16 April at noon.

## Scenario 3: ChatGPT writes, Claude reviews

This follows on from scenario 2, so BizSpec 001 exists. You carry the files between the two apps. They do not message each other in the background.

**1. In ChatGPT, write.** Attach your three files and BizSpec 001, or pick them from Drive. **Paste:**

```text
Read my Brain files. You are the writer. Draft a short note to the growers from BizSpec 001.
```

> **ChatGPT:** Draft: "Please bring your plants on Saturday morning..."

Save the draft as a file, for example `Outputs/grower-note.md` in My Brain.

**2. In the same chat, hand it over. Paste:**

```text
Hand this to Claude as reviewer, read-only. Task: check the grower note against BizSpec 001.
```

> **ChatGPT:** Here is handoff AB-HO-0001. Attach it for Claude with your three files, BizSpec 001 and the draft note. Approve?
>
> **You:** Approved.

If ChatGPT cannot write to your files, save the handoff yourself in `_System/Handoffs/` in My Brain. Create that folder the first time.

**3. In Claude, review.** Open a new chat. Attach your three files, the handoff, BizSpec 001 and the draft note. **Paste:**

```text
You are the reviewer. Pick up handoff AB-HO-0001.
```

> **Claude:** AB-HO-0001. One mismatch: the note says Saturday morning, but BizSpec 001 says drop-off ends on Friday at noon. Proposed fix: "Please bring your plants by Friday 16 April, noon." I changed nothing.

**4. Back in ChatGPT, fix it.** Copy Claude's whole answer. Type this line, paste the answer under it and send:

```text
Here is Claude's answer to AB-HO-0001. Store it, then show me the fix.
```

> **ChatGPT:** Stored as AB-HO-0001 - Return. Proposed fix for the note: "Please bring your plants by Friday 16 April, noon." Approve?
>
> **You:** Approved.

If ChatGPT cannot write to your files, save both texts yourself.

**Why read-only:** the reviewer can point out problems but cannot change your work. You decide what gets fixed.

## Scenario 4: On your PC and away from it

You work on your PC with Codex or Claude Code, and on your phone with ChatGPT or Claude. All of them need the same Brain, so its **one home is Google Drive**. The files you build can stay in a normal folder on the PC.

**Before you start.** Connect Drive in each app you use, as shown in [Choose one home](getting-started.md#choose-one-home). Then put a note in each app that says where My Brain is, as shown in [One Brain for every project](#one-brain-for-every-project-beta). Without that note, add the links to your three files to the first message.

**1. On your PC.** Open the project folder in Codex or Claude Code. **Paste:**

```text
Read my Brain files. Where did we leave off, and what's next?
```

Check that it says it reads the live files in Drive. Then type your task, for example:

```text
Build a page for the plant sale from BizSpec 001. You may create sale-page.html in this folder.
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

> **Claude:** The sale page is built. Next action: test it on a phone.

**4. Back at the PC.** Start a new chat with the same prompt. There is nothing to copy, because every app used the same files.

The phone sees your notes, not the page itself, because `sale-page.html` is only on the PC. Put a file in Drive too if you need it while you are away.

**If your home is a folder on the PC instead,** Codex and Claude Code work with it right away, but your phone cannot see it. Attach the three files to a chat when you need them there.

The phone apps are not tested yet.

## Set it once in ChatGPT

If Google Drive is connected, you can skip attaching files. Put a pointer to your Brain in ChatGPT's instructions once.

1. Open each of your three files in Drive and copy its link.
2. In ChatGPT on the web, open **Settings → Personalization → Custom instructions**. Add this under what is already there, with your links:

```text
My Brain: When I ask where we left off, or start a task, first read these three files from my Google Drive: BRAIN.md [link], CURRENT.md [link], BIZSPEC_INDEX.md [link]. Say whether you read live files. Then tell me where we left off and the next action.
```

3. Open a new chat and type `Where did we leave off?`. The answer should quote your exact checkpoint line.

This was tested in ChatGPT on the web. The Codex desktop app does not read these instructions. For Codex, Claude and Claude Code, see [One Brain for every project](#one-brain-for-every-project-beta).

Built-in memory can also help. In testing, fresh ChatGPT and Claude chats with Drive connected found the Brain from memory alone. Memory keeps only some things, so do not rely on it.

## One Brain for every project (beta)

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

If your home is Drive, replace the first line of the note with the links to your three files, and connect the app to Drive. See [Choose one home](getting-started.md#choose-one-home).

For ChatGPT and Claude, connect Google Drive and use the note in [Set it once in ChatGPT](#set-it-once-in-chatgpt). A web chat cannot open a folder on your PC.

**2. Work in any project.** Open the project's folder, start a new chat and **paste:**

```text
Use BizSpec 001 from my Brain for this project. What's next?
```

> **Codex:** I read your Brain in C:/Users/me/My Brain and BizSpec 001. Next action: add the drop-off time to the sale page.

**3. Save as usual.** The checkpoint goes to My Brain, not to the project folder. The app may ask for permission, because My Brain is outside the open project. Read the path before you allow it.

**Good to know:**

- Give each project its own BizSpec, and its own line for the next action in `CURRENT.md`.
- Save from one chat at a time. Two chats saving together can overwrite each other.
- If an app cannot open files outside its project, attach the three files.

**This is a beta.** See [what has been tested](tested.md) before you rely on it.

## Private Git (beta)

It passed a first test with Claude on one computer. See [what has been tested](tested.md).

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

4. Run the [test](getting-started.md#test-it-any-time). After changing `CURRENT.md`, save the new checkpoint.

```sh
git diff -- CURRENT.md
git add -- CURRENT.md
git commit -m "Save checkpoint"
git show HEAD:CURRENT.md
```

5. If you configured the private remote, push with `git push`. On a second machine clone your **private** repository, or run `git pull --ff-only` from a clean checkout. Verify `git log -1 --oneline` matches the source. If the branches diverge, stop and review both changes before continuing.

**A successful Git test** recovers the committed phrase from a clean checkout. Avoid pushing personal files to this starter repository.

## Keep a PC and Drive in sync

You do not need this if you [chose one home](getting-started.md#choose-one-home). Agentic Brain does not sync a computer folder with Drive. If you want both, you have two choices.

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
