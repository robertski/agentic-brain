# Adapters

Adapters connect replaceable tools to the same canonical Agentic Brain.

## Model adapters

- ChatGPT
- Claude
- Gemini
- Codex and coding agents
- Local models

A model adapter explains how to load the Brain's hot context, register Brain Sessions, respect permissions, create checkpoints, and write approved updates (or return exact write-back patches when it cannot write).

## Storage adapters

- Git
- Google Drive
- Local filesystem
- Future providers

A storage adapter explains canonical paths, revision behavior, permissions, conflict handling, and synchronization.

## Rule

Adapters must not redefine the Brain's knowledge model or become the exclusive owner of canonical state.
