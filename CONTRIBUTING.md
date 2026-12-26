# Contributing

Thanks for helping improve Agentic Brain. The project is a provider-neutral protocol, so the bar is: does the change keep the Brain portable, small to load, and honest about authority?

## In scope

- Protocol docs (`docs/`), prompts (`prompts/`), templates (`templates/`), adapters (`adapters/`), and examples (`examples/`).
- Findings from real use on any provider: what broke, what an agent misread, what loaded more context than it needed.

## Principles

1. **Provider-neutral.** Rules should work for ChatGPT, Claude, coding agents, and future providers. Put provider-specific guidance in an adapter.
2. **Small hot context.** BRAIN, CURRENT, and BIZSPEC INDEX templates must stay within roughly 2,000 words combined. Everything else loads on demand.
3. **Canonical state lives in the Brain, not the chat.** Pending work, sessions, and handoffs must be recoverable from canonical storage.
4. **Proposals stay proposals.** Nothing an agent produces becomes authority without approval.

## How changes get in

1. Open an issue to report a problem or suggest an idea.
2. To change something yourself, fork this repository, make the change on a branch and open a pull request against `main`.
3. The owner reviews every pull request and decides what is merged.

Run the offline tests before you open a pull request:

```sh
python3 -m unittest discover -s tests
```

## Pull requests

- Describe the problem first, ideally with a real (anonymized) example.
- Say how you validated the change: which provider surface, which prompt, what happened.
- Never include content from a real Brain. Use fictional examples like `examples/sample-brain/`.
- Keep wording plain. Agents follow these files literally.

## License

By contributing, you agree that your contributions are licensed under the Apache License 2.0, the same license as the project.
