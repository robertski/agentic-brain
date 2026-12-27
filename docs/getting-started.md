# Set up your first Brain

Choose one path. Each uses the same [three starter files](../starter/) and the same [restart test](#restart-test).

Download this repository using **Code → Download ZIP** and extract it. Copy the entire `starter` folder outside the extracted repository. Rename the copy `My Brain`. Keep file extensions visible so you can spot names like `CURRENT.md.txt`.

| File | What to edit |
|---|---|
| [BRAIN.md](../starter/BRAIN.md) | Set your name or alias, preferred storage and private location. |
| [CURRENT.md](../starter/CURRENT.md) | Keep the fictional workshop for the first test. Afterwards replace it with your goal, progress and next action. |
| [BIZSPEC_INDEX.md](../starter/BIZSPEC_INDEX.md) | Leave it unchanged until you add more topics. |

To see how a whole session looks, read [See it in action](see-it-in-action.md).

## Do I need a Project?

No. Your Brain lives in your files. A Project only saves you from pointing to them in every chat.

| App | Project needed? | Without a Project | With a Project |
|---|---|---|---|
| ChatGPT | No, optional | [Set it once](#easiest-set-it-once-in-your-apps-instructions) in Custom Instructions, or point to the three files in each new chat. | Add the three files to the Project once, then start your chats inside it. |
| Claude | No, optional | Point to the three files in each new chat through a connected Drive, or attach the latest copies. | Add the three files to the Project once, then start your chats inside it. |
| Coding agents such as Claude Code or Codex | No | Open your My Brain folder in the agent and ask it to read the three files. See [On your PC](#on-your-pc). | Not needed. The folder does this job. |

Use this start prompt in every route. For your first test, use the prompt in the [restart test](#restart-test) instead.

```
Read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md from My Brain.
Tell me where we left off and the next action. Then help me with: [your task]
```

### Easiest: set it once in your app's instructions

If Google Drive is connected to the app, you can skip attaching files. Put a pointer to your Brain in the app's global instructions once. Every new chat then knows where to look.

1. Open each of your three files in Drive and copy its link.
2. In ChatGPT on the web, open **Settings → Personalization → Custom instructions** and add this line under what is already there. Replace the three links with yours.

```
My Brain: When I ask where we left off, or start a task, first read these three files from my Google Drive: BRAIN.md [link], CURRENT.md [link], BIZSPEC_INDEX.md [link]. Say whether you read live files. Then tell me where we left off and the next action.
```

3. Open a new chat and type `Where did we leave off?`. The answer should quote your exact checkpoint line.

This was tested in ChatGPT on the web. The Codex desktop app does not read these instructions, so in Codex use the start prompt or [open the folder](#on-your-pc). Claude's personal preferences have not been tested yet.

Built-in memory can also help. In testing, fresh ChatGPT and Claude chats with Drive connected found the Brain from memory alone and quoted a detail that only existed in the file. Memory keeps only some things, so do not rely on it. Use the instructions above or the start prompt.

### Without a Project (ChatGPT or Claude)

1. Open a new chat.
2. Add the three files to your first message. Attach them from your computer, or pick them from Google Drive if it is connected.
3. Paste the start prompt into the same message and send it.
4. Before you leave, paste the [checkpoint prompt](../prompts/checkpoint.md). If the assistant cannot write to your files, copy its text into your own `CURRENT.md` and save it.
5. Next time, repeat from step 1 with the latest files.

### With a Project (ChatGPT or Claude)

1. Create a Project and add the three files to its files or knowledge.
2. Set the Project instructions to `Read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md. Tell me where we left off and the next action before starting my task. Stop if a file is missing.`
3. Start each new chat inside the Project. Check that it sees the latest checkpoint before giving it your task.
4. Save before you leave, as in step 4 above. If the Project holds uploaded copies, replace `CURRENT.md` there after each save.

### On your PC

Coding agents such as Codex and Claude Code read your files straight from your computer. Use them with a [local folder](#local-folder) or a folder synced from Drive.

1. Open your My Brain folder in the agent, or name its full path in your first message, such as `C:\Users\you\Documents\My Brain`. There is nothing to attach.
2. Paste the start prompt as your first message.
3. Before you leave, use the [checkpoint prompt](../prompts/checkpoint.md). With your approval, the agent can edit `CURRENT.md` in the folder.

Tested on Windows with the Codex desktop app and with Claude Code. Each read the checkpoint from the local folder and saved a new one there, and Claude Code picked up the checkpoint that Codex had saved.

### Switching between ChatGPT and Claude

Save in one app, then continue in the other. This works because both read and write the same files.

1. In the first app, finish your work and save with the [checkpoint prompt](../prompts/checkpoint.md). Ask it to add a line to a short save log in `CURRENT.md` naming the app.
2. Open a new chat in the other app. Use the start prompt or your saved instructions.
3. Check that it quotes the new checkpoint and names the app that saved last.

In testing, ChatGPT saved a checkpoint to Drive and a fresh Claude chat read it exactly. Then Claude saved, and a fresh ChatGPT chat read Claude's checkpoint exactly.

When you save, update every line that changed, including the open question. One test save left an answered question in place, and the next app reported it as still open.

An attached file is a copy. Changes made in the chat do not reach your own file until you or the assistant saves them there.

If you work in both ChatGPT and Claude, you do not need a matching Project in each. Point both at the same files.

## Google Drive

This route uses a regular Google Drive folder. You do not need a Google Cloud project or the gcloud CLI.

1. Set the storage in your copy of `BRAIN.md` to Google Drive and the location to the intended folder path. In Drive, upload **My Brain** as a folder to a private location. Check who can access the parent folder before uploading.
2. Confirm all three files appear once. Open them to check their contents. If your assistant can read only native Google Docs, create one Google Doc per file, keep its exact name and paste the text. Use a single active set of files.
3. In ChatGPT or Claude, use the Drive connection if available to select the three files. You can also give a connected assistant their private links. A link alone does not grant access. Avoid public sharing.
4. If the assistant cannot open them, download the three current files and attach them to the chat. Treat those as snapshots. If sharing data with the provider is restricted, stay with an approved local tool.
5. Run the [restart test](#restart-test). For Markdown files, edit the local copy and replace the existing file in Drive. Reopen it and confirm the new phrase. For native Docs, edit the existing document directly. Do not create a duplicate with the same name.

**A successful Drive test** reads the updated checkpoint from the existing Drive file. A re-uploaded snapshot tests manual recovery only.

## Local folder

1. Keep **My Brain** in a private location you control, outside the starter repository. Set `BRAIN.md` to local storage and enter the folder path.
2. Open that folder in a file-aware assistant with read access. If you use a browser chat, attach the three files. Attaching them sends copies to the provider. A path pasted into a web chat does not grant disk access.
3. Use a plain-text editor to save changes in the original files. Check the file after saving. With uploads, attach the updated copies to each new chat.
4. Run the [restart test](#restart-test). Keep a separate private backup if losing the device would lose the work.

**A successful local test** reads the latest on-disk file. No Git installation is needed.

## Private Git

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

In a new conversation with access to the three files, paste this prompt.

```text
Read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md from My Brain.
Tell me whether you read live files or snapshots.
What have we finished, what is still open and what should I do next?
Read only. If anything is missing, name the missing file and stop.
```

Expect five minutes reserved for introductions, an open choice of discussion example and one ten-minute feedback exercise to draft.

1. Outside the chat, change the word `initial` on the checkpoint line in `CURRENT.md` to a phrase you choose. Keep that phrase out of the prompt.
2. Save it to your selected storage and reopen the saved version. For Git, commit the change. For Drive, verify the file in Drive.
3. Start another conversation with no previous transcript. Point it to the same files or attach the latest copies. Try another provider if you have access.

```text
Read the three files from My Brain again. Tell me the exact checkpoint
and the next action. Name your source. Stop if you cannot verify them.
```

**Pass** means the answer includes the exact new phrase and the feedback exercise. Record whether this worked from a live source or from a snapshot. If the phrase is missing, preserve both versions and check the source before restoring anything.

## Troubleshooting

| Symptom | What to do |
|---|---|
| The first answer describes the starter repository | Select only the three files in your own My Brain folder. |
| The new chat reports the old phrase | Check the folder, branch, duplicate filenames and attachment dates. Reopen the source and refresh access. |
| The assistant can read but cannot save | Ask for the exact replacement text. Save it yourself and reopen it. |
| The app freezes during a save | Reopen the destination first. If the change exists, resume from it. If the outcome is unknown, keep the draft and compare versions before trying again. |
| The assistant opens the wrong `CURRENT.md` | Drive may hold more than one file with that name. Give links to your three files instead of names, or keep a unique folder name. |
| Drive and local copies disagree | Preserve both. Compare their contents and decide which change to keep in the primary copy. |

## Start real work

Replace the workshop with one objective, what is finished, a blocker and one next action. Reuse the [checkpoint prompt](../prompts/checkpoint.md) before leaving a chat. Never save secrets or an entire transcript by default.

As work grows, use the [full folder layout](../templates/brain/README.md), [setup prompt](../prompts/setup.md) and [handoff protocol](brain-protocol.md). Keep the same three starting files. Add deeper records only when useful.

## More prompts

Copy these into a chat when you need them. They assume the full folder layout.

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
