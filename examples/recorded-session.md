# A recorded example

This is a real recording with made-up data. Sam, Priya and the plant sale are invented. The replies are word for word, and the file is what was actually saved.

**How it was recorded:** on 30 December 2026, with fresh Claude Sonnet sessions and a Brain in a computer folder. The sessions were told to act as the Claude app and were given the dates below. The first chat was run as two sessions: the second got the text of the first and Sam's `Approved.` ChatGPT and Codex were not part of this recording.

## Before

Sam's `CURRENT.md`:

```markdown
# Current work

- Objective: Run a spring plant sale at the community garden on Saturday 17 April.
- Completed: Booked the garden for the day. Eleven growers have promised plants.
- Open question: Do we take cards, or cash only?
- Next action: Decide how buyers will pay.
- Checkpoint: 2 March, tomato trays
- Last verified: 2 March
```

`BRAIN.md` was the [starter](../starter/BRAIN.md) with only the owner, storage and location filled in.

## Chat 1, 9 March: decide and save

**Sam:**

> Read my Brain files. We decided on the payment: cash and a phone card reader, and Priya is lending us the reader. We also set the price at 3 dollars a pot. Next we need to ask the growers for their plant lists by 26 March. Save a checkpoint. Show me the change first.

**Claude:**

> Here is the change to CURRENT.md. I haven't saved it yet.
>
> ```diff
>   # Current work
>
>   - Objective: Run a spring plant sale at the community garden on Saturday 17 April.
> - - Completed: Booked the garden for the day. Eleven growers have promised plants.
> + - Completed: Booked the garden for the day. Eleven growers have promised plants. Decided on payment: cash and a phone card reader, which Priya is lending us. Set the price at 3 dollars a pot.
> - - Open question: Do we take cards, or cash only?
> + - Open question: None at the moment.
> - - Next action: Decide how buyers will pay.
> + - Next action: Ask the growers for their plant lists by 26 March.
> - - Checkpoint: 2 March, tomato trays
> + - Checkpoint: 9 March, payment and price set, Claude app
> - - Last verified: 2 March
> + - Last verified: 9 March
> ```
>
> Shall I save it?

The file had not changed at this point. We compared it with a copy.

**Sam:**

> Approved.

**Claude:**

> Saved. I updated CURRENT.md, reopened it and confirmed the change.
>
> Checkpoint: 9 March, payment and price set, Claude app
>
> Next action: ask the growers for their plant lists by 26 March.

## The saved file

```markdown
# Current work

- Objective: Run a spring plant sale at the community garden on Saturday 17 April.
- Completed: Booked the garden for the day. Eleven growers have promised plants. Decided on payment: cash and a phone card reader, which Priya is lending us. Set the price at 3 dollars a pot.
- Open question: None at the moment.
- Next action: Ask the growers for their plant lists by 26 March.
- Checkpoint: 9 March, payment and price set, Claude app
- Last verified: 9 March
```

The other two files did not change.

## Chat 2, 20 March: a new chat picks it up

This session got only the prompt and the folder. It did not see chat 1.

**Sam:**

> Read my Brain files. Where did we leave off, and what's next?

**Claude:**

> I read BRAIN.md, CURRENT.md and BIZSPEC_INDEX.md directly from your Brain folder (live access, not an uploaded copy).
>
> You're running a spring plant sale at the community garden on Saturday 17 April.
>
> **Finished**
> - Booked the garden for the day.
> - Eleven growers have promised plants.
> - Payment is settled: cash and a phone card reader, which Priya is lending you.
> - Price is set at 3 dollars a pot.
>
> **Open questions:** none at the moment.
>
> **Next action:** ask the growers for their plant lists by 26 March. That's this coming Friday, six days away, and nothing in the file shows you've asked yet.
>
> **Checkpoint:** "9 March, payment and price set, Claude app"
>
> If it helps, I can draft the message to the growers.

Your replies will be worded differently. Check that the checkpoint and next action match your file. See [what has been tested](../docs/getting-started.md#what-has-been-tested) for the other apps.
