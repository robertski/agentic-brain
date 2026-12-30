# What has been tested

These are the recorded tests of the v0.1 preview. All of them used made-up files.

| | Claude | ChatGPT | Codex |
|---|---|---|---|
| Save, and work from files another app saved, with longer prompts | Passed | Passed | Passed |
| The short prompts | Passed, mostly one try each | Tried by the owner, no recorded test | Not yet |
| Filing documents, on and off | Passed, one try each | Not yet | Not yet |
| Advice, on and off | Passed, one try each | Not yet | Not yet |
| Private Git (beta) | Passed on one computer | Not checked | Not yet |
| Phone apps | Not yet | Not yet | Not applicable |

One pass shows that it worked once. Assistants do not always answer the same way. The Claude tests of the short prompts ran in Claude Code sessions, not in the Claude app.

## Details

**First save from the README.** On 30 December 2026, fresh Claude sessions followed the three steps with uploaded copies of the starter. They gave the next action, showed the change, and after approval gave the full `CURRENT.md`. A new session with that file gave the right decision, next action and checkpoint. The approval step ran as a separate session. This was not run in a real browser chat.

**Full run on the current files.** On 30 December 2026, all 36 feature tests listed further down were repeated with the simplified `BRAIN.md`, plus one test of the README's three steps. All 37 passed with fresh Claude Sonnet sessions in Claude Code, one try each, with made-up files.

- In the six tests with an `Approved` step, a new session continued from the text of the first part.
- In the README test, the files were pasted into the message, not attached in a real browser chat.
- Google Drive, the Claude app, ChatGPT and Codex were not part of this run.
- After the run, the [setup prompt](../prompts/setup.md) got the exact folder layout for BizSpecs. A repeat of that one test passed.

**Short prompts.** On 29 December 2026, fresh Claude sessions tried them with made-up files. They covered start, save, create a BizSpec, hand over, pick up and bring back an answer. Claude showed each change to your existing files before making it, saved the handoff only after approval, and as reviewer changed nothing. One session had only copies and gave back the full `CURRENT.md` to save by hand.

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

**Feature by feature, first run.** Earlier on 30 December 2026, fresh Claude Sonnet sessions tried 36 features with made-up files in a computer folder, usually once each. 35 passed at first. Sending a Brain Channel message failed because new messages went in the wrong folder. After a wording fix, it passed too. New in this run:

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
- Using the two prompts in [Private Git](scenarios.md#private-git-beta), one got the latest version first, then showed the checkpoint and waited for approval.

The repositories were on one computer. This did not cover GitHub, two real computers or other apps.

**Everyday use.** The owner of this project also uses Agentic Brain regularly on a Mac and in the cloud. The owner has also tried the short prompts in ChatGPT. That is personal experience, not one of the recorded tests here.

**Not tested yet:**

- the short prompts, including the tidy-up prompt, in Codex, and in ChatGPT with a recorded test;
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
