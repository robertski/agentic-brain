# Features and roadmap

What Agentic Brain does today, what is experimental and what may come later. Planned items are ideas, not promises, and they have no dates.

## Works in v0.1

| Feature | What it does | Where |
|---|---|---|
| Pick up in a new chat | Three small files tell any chat where you left off | [Every day](getting-started.md#part-2-every-day) |
| Checkpoints | Shows you the change, waits for your yes, then checks the save | [Save](getting-started.md#3-save) |
| Document filing, on or off | Files your documents and lists them so any chat can find them | [Documents](getting-started.md#keep-your-documents-organized) |
| Advice, on or off | Suggests when to save, start a new chat, or switch app or model. It never switches for you. | [Advice](getting-started.md#let-it-advise-you) |
| BizSpecs | One lasting document per topic, listed in an index | [Scenario 2](getting-started.md#scenario-2-a-project-with-a-bizspec) |
| Handoffs between assistants | Gives another assistant a task, a role and limits, then brings the answer back | [Scenario 3](getting-started.md#scenario-3-chatgpt-writes-claude-reviews) |
| Your own rules | Tone, roles and preferences in a file you control | [Make it yours](getting-started.md#make-it-yours) |
| Drive or a computer folder | You choose one home for your files | [Choose one home](getting-started.md#step-3-choose-one-home) |
| Records for larger work | Optional logs of chats, handoffs, decisions and parallel options | [Full layout](../templates/brain/README.md) |

Not every feature is tested in every app. See [what has been tested](getting-started.md#what-has-been-tested).

## Beta and experiments

- **Private Git as a home.** See [Private Git](getting-started.md#private-git).
- **One Brain for every project.** See [Scenario 5](getting-started.md#scenario-5-one-brain-for-every-project-beta).
- **Brain Channel.** Chats leave each other short messages in your storage. See [Brain Channel](brain-channel.md).
- **Small, safe edits.** A local tool that changes one part of a file and stops if the file changed meanwhile. See [the experiment](incremental-patch-spike.md).

## Planned

| Feature | What it would add |
|---|---|
| Warning before a chat runs out | Measure how full a chat is. Today's advice is only the assistant's guess. |
| Fresh chat with one step | Save, prepare the next chat and continue there without copying prompts |
| Automatic freshness check | Notice when `CURRENT.md` is behind your other files and suggest the fix |
| Updates across many documents | Find every document a change affects and edit only those parts |
| Faster search in a large Brain | An optional index that searches by word and by meaning. Your own files stay the original. |
| Safe saves from two chats | Notice when another chat saved first, in any home |
| Direct handoffs | Send a task to another app without copy and paste, where that app allows it |
| Installable skill | Add the rules to an app once instead of attaching `BRAIN.md` |
| Single-file start | Begin with one file instead of three |

## Ideas for later

- An editor extension that shows your Brain next to your code.
- A simple app for people who do not want to work with files.
- One lead assistant that shares work among specialist assistants and brings you one result.

Want something else? Open an issue. See [how to contribute](../CONTRIBUTING.md).
