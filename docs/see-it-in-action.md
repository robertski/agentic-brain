# See it in action

Four short scenes with a made-up bakery. Each shows what to attach, where it goes and what to paste. The chats are invented examples, not real transcripts. Your assistant will word things differently.

| Scene | Use it when |
|---|---|
| [1. One chat](#1-one-chat-no-project) | You want to start now, with no Project |
| [2. A Project with a BizSpec](#2-a-project-with-a-bizspec) | You return to the same topic often |
| [3. Two assistants with roles](#3-two-assistants-with-roles) | You want one to write and another to check |
| [4. A local folder and Drive](#4-a-local-folder-and-drive) | You work on a PC and also away from it |

**Before any scene:** copy the [starter](../starter/) folder, rename it `My Brain` and fill in `BRAIN.md`. Put your own goal and next action in `CURRENT.md`. In these scenes it holds the bakery's. See the [setup guide](getting-started.md).

**Your three files** are `BRAIN.md`, `CURRENT.md` and `BIZSPEC_INDEX.md`.

## 1. One chat, no Project

**Attach** to the first message of a new ChatGPT or Claude chat: your three files. Attach them from your computer, or pick them from Google Drive if it is connected.

**Paste** in the same message, then send:

```text
Read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md from My Brain.
Tell me where we left off and the next action. Then help me with: choosing pickup days for online cake orders
```

> **Assistant:** You are planning online cake orders. Next action: choose the pickup days. Which days suit you?
>
> **You:** Thursday to Saturday.

**Paste** before you leave, to save:

```text
Summarize our objective, completed work, open questions and next action.
Show the exact proposed change to CURRENT.md. Wait for approval.
After approval, update only my private CURRENT.md if you have write access.
Reopen it and confirm the saved checkpoint. If you cannot write, provide
the exact replacement text for me to save. Do not claim it is saved.
```

> **Assistant:** Proposed change to CURRENT.md. Completed: pickup is Thursday to Saturday. Next action: set prices.
>
> **You:** Approved.

**Save:** if the files were attached, the assistant only has copies. Copy its text into your own `CURRENT.md` and save it.

**Next time:** open a new chat, attach the three files again with the new `CURRENT.md`, and paste the first prompt with your next task.

## 2. A Project with a BizSpec

A BizSpec is one document that holds the goal, rules and decisions for a topic, so you do not explain them again.

**Set up once,** in ChatGPT or Claude:

1. Create a Project.
2. **Attach** your three files to the Project's files.
3. **Paste** this into the Project's instructions:

```text
Read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md. Tell me where we left off and the next action before starting my task. Stop if a file is missing.
```

**Paste** into a new chat inside the Project. Attach nothing:

```text
Create a BizSpec for: online cake orders
Read BIZSPEC_INDEX.md first and use the next free number.
Draft it with these parts: status, goal, rules, approved decisions, open questions.
Ask me about anything you would have to guess.
Show me the full draft, its file name and the exact line to add to BIZSPEC_INDEX.md. Wait for my approval.
After approval, save both if you have write access, then reopen them to confirm.
If you cannot write, give me the exact text for each file. Do not claim it is saved.
```

> **Assistant:** Draft of 001 - Online Cake Orders. Goal: take orders without phone calls. Rules: 48 hours' notice, payment up front. Open question: do you deliver?
>
> **You:** No delivery. Approved.

**Save** two things if the assistant cannot write to your files:

- The BizSpec, as `BizSpecs/001 - Online Cake Orders/001 - Online Cake Orders - BizSpec.md` in My Brain.
- The new line, in your own `BIZSPEC_INDEX.md`. If the Project holds uploaded copies, replace that file there too.

**A week later,** open a new chat in the Project. If Drive is not connected, attach the BizSpec file to that chat. Then type:

```text
Can a customer order a cake for tomorrow? Check BizSpec 001.
```

> **Assistant:** No. BizSpec 001 requires 48 hours' notice.

## 3. Two assistants with roles

ChatGPT is the writer and Claude is the reviewer. Both use the same Brain in Google Drive. This scene follows on from scene 2, so BizSpec 001 exists.

**Set up once:** handoffs need the full folder layout. In a chat that can write to your Drive, attach your three files and paste the [setup prompt](../prompts/setup.md). Tell it to keep your existing files.

### Step 1: ChatGPT writes

**Attach** to a new ChatGPT chat: your three files and BizSpec 001, or pick them from Drive.

**Paste:**

```text
Read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md from My Brain.
Tell me where we left off and the next action. Then help me with: writing the cake order page.
Your role: writer. Follow BizSpec 001. Show me the draft and save it in Outputs/ after I approve it.
```

> **ChatGPT:** Here is the draft: "Order today, collect tomorrow..."
>
> **You:** Approved. Save it.

### Step 2: ChatGPT hands it over

**Paste** in the same ChatGPT chat:

```text
Hand this to Claude. Claude's role: reviewer. Work Mode: REVIEW. Write authority: none.
Task: check the order page against BizSpec 001 and list every mismatch.

Create a material Agentic Brain handoff from the current work.

1. Identify relevant BizSpec(s).
2. Identify originating_session_id and coordinator_session_id; they may differ.
3. Determine Work Mode and optional Work Area / Option Track.
4. Verify/reconcile CURRENT.
5. Reserve target_session_id in SESSION INDEX before send.
6. Retrieve only the smallest authoritative context.
7. Create `AB-HO-<sequence>`.
8. Pin revision_id plus modified_time after final pre-send writes.
9. Record target_capabilities separately from write_authority.
10. For EXPLORE, state option_track and option_output_destination when persistence is useful.
11. Compile the contract into the shortest reliable target prompt.
12. Persist only material handoffs.

Do not copy the source conversation. Do not fabricate capabilities, IDs, links, permissions, or access.
```

> **ChatGPT:** Created AB-HO-0001. Claude's reserved session is AB-S-0002. Here is the prompt for Claude.

If ChatGPT cannot save to Drive, save the handoff yourself in `_System/Handoffs/`.

### Step 3: Claude reviews

**Attach** to a new Claude chat, or pick from Drive: your three files, the AB-HO-0001 handoff, BizSpec 001 and the draft page.

**Paste:**

```text
Your role: reviewer. Pick up handoff AB-HO-0001.

1. Read the Handoff ID and preserve BizSpec scope, Work Mode, optional Work Area and Option Track.
2. Use the reserved target_session_id. If it collides or is absent when required, report the blocker; do not mint a competing "next" ID.
3. Locate the canonical Brain.
4. Load BRAIN, CURRENT, and BIZSPEC INDEX first.
5. Verify CURRENT and pinned context. Compare revision IDs when available; otherwise compare modified_time and label the result Proxy-Verified.
6. Load only the deeper context required.
7. Report target_capabilities separately from write_authority.
8. Perform only the bounded task.
9. Keep EXPLORE/REVIEW/CHALLENGE/SYNTHESIZE outputs non-canonical until approved.
10. Produce a Return Contract with context_loaded, revisions_observed, proposed_write_back, and option/output metadata when applicable.

Do not assume access to the source conversation and do not broaden authority.
```

> **Claude:** Return for AB-HO-0001. One mismatch: the page offers collection tomorrow, but BizSpec 001 requires 48 hours' notice. Proposed fix: "Order at least 48 hours ahead." I changed nothing.

### Step 4: ChatGPT fixes it

**Copy** Claude's whole answer. **Paste** it into the ChatGPT chat under this text:

```text
Here is Claude's return for AB-HO-0001. Store it with the handoff and show me the fix to the order page. Wait for my approval before you change the page.
```

> **ChatGPT:** Return stored. Proposed fix: the page will say "Order at least 48 hours ahead." Approve?
>
> **You:** Approved.

You start each step and approve the result. The two assistants do not message each other in the background. IDs such as AB-HO-0001 count up, so yours may differ.

## 4. A local folder and Drive

The folder on your PC is the main copy. Drive holds a second copy for when you are away. v0.1 does not sync them for you.

### On your PC

**Attach** nothing. Open your My Brain folder in Codex or Claude Code. For Claude Code, open a terminal in that folder and run `claude`.

**Paste:**

```text
Read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md from My Brain.
Tell me where we left off and the next action. Then help me with: building the cake order page from BizSpec 001.
You may create Outputs/order-page.html. Ask before changing anything else.
```

> **Codex:** Created Outputs/order-page.html.

**Paste** the save prompt from [scene 1](#1-one-chat-no-project), then reply `Approved`. The agent updates `CURRENT.md` in the folder.

### Before you leave the PC

**Upload** the new `CURRENT.md` to My Brain in Drive and replace the old one. Upload any other file you changed. Check that Drive has only one `CURRENT.md` in that folder.

### Away from your PC

**Attach** to a new ChatGPT or Claude chat: your three files, picked from Drive.

**Paste:**

```text
Read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md from My Brain.
Tell me where we left off and the next action. Then help me with: the next action
```

> **Claude:** The order page is built. Next action: test it on a phone.

If you save while you are away, copy the new `CURRENT.md` back to the PC folder before you work there again.

## The pattern

Open, read the Brain, work, save, pick up anywhere.
