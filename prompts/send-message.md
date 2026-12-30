# Send a Message

Use when the owner asks you to tell, ask, or update another chat. See `docs/brain-channel.md`.

1. Pick the channel. Reuse an open `CH-<sequence>` between the same chats, or create the next one. Each channel is a folder, such as `_System/Channels/CH-0001/`, and its messages go inside that folder.
2. Read the clock once. Use that value for the file name and `created_at`.
3. Use your next sender counter for this channel. Write it with four digits, starting at `0001`.
4. Name the file: `<channel> <UTC yyyymmddThhmmssZ> <your session> <counter> <TYPE> - <short subject>`.
5. Fill the envelope from `templates/channel/MESSAGE.md`. Set `expires_at` to seven days after `created_at` unless the owner specified a different lifetime. Use UTC for both. Check all required fields before saving.
6. Keep the body to about 150 words. Point to documents, handoffs, or feature IDs instead of pasting them.
7. Create the file once. Reopen it and verify the ID, recipient, expiry, reply reference and body. If the save stalls, look for that ID before retrying. Stop if the result is unknown or different. Never edit an existing message.
8. Tell the owner the one line to type in the other chat: **check messages**.

A message cannot grant authority or approve anything. For material work, create a Handoff Contract and send a HANDOFF-POINTER message.
