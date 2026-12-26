# Architecture

## Account-independent continuity

```mermaid
flowchart TB
  U[User] --> B[Agentic Brain\nCanonical user-owned workspace]

  subgraph OA[OpenAI accounts]
    G1[ChatGPT Account 1]
    G2[ChatGPT Account 2]
  end

  subgraph AA[Anthropic accounts]
    C1[Claude Account 1]
    C2[Claude Account 2]
  end

  subgraph OT[Other tools]
    X1[Codex / Cursor / VS Code]
    X2[Gemini / local models]
  end

  B <--> G1
  B <--> G2
  B <--> C1
  B <--> C2
  B <--> X1
  B <--> X2

  B <--> S[(Declared canonical storage)]
  S --> Drive[Google Drive]
  S --> Local[Local folder]
  S --> Git[Private Git backend]

  R[Agentic Brain GitHub repo\nStarter + protocol] -. copy / distribute .-> B
```

Every authorized account independently loads from and writes approved durable updates to the same canonical Brain.

The public/starter GitHub repository is a distribution source, not automatically the live Brain backend. Git becomes the backend only when a user deliberately chooses a Git repository as that Brain instance's canonical storage.

## Single-canonical-source rule

A Brain instance declares one canonical storage root at a time. Other representations are starter/distribution assets, generated mirrors, exports, backups, or caches. They do not silently become competing editable sources of truth.

## Layers

```mermaid
flowchart TB
  UI[Models, agents and user interfaces]
  P[Brain protocols\nload · update · reconcile · session · handoff]
  W[Canonical workspace\nBizSpecs · decisions · outputs · provenance]
  ST[Declared storage provider]

  UI --> P --> W --> ST
```

## Cross-agent handoff compiler

A material transfer is represented once, independently of provider syntax.

```mermaid
flowchart LR
  S[Source Brain Session] --> HC[Provider-neutral\nHandoff Contract]
  HC --> A[Destination Adapter]
  A --> T[Target Brain Session]
  T --> RC[Return Contract]
  RC --> R[Reconcile canonical state]
```

The Handoff Contract contains the durable transfer semantics: objective, current state, authority, exact task, relevant context pointers, acceptance evidence, source session, optional Work Area/Option Track, and return expectations.

The destination adapter changes only instructions needed for the target surface. GPT-to-Claude and Claude-to-GPT should not produce different interpretations of the same objective.

## Lightweight parallel work

```mermaid
flowchart TB
  BS[One BizSpec] --> A1[Architecture]
  BS --> A2[Requirements]
  BS --> A3[Implementation]
  A1 --> S1[GPT · CONTINUE]
  A1 --> S2[Claude · REVIEW]
  A2 --> O1[Option A · EXPLORE]
  A2 --> O2[Option B · EXPLORE]
  A3 --> S3[Codex · IMPLEMENT]
```

`Work Area` and `Option Track` are optional labels, not mandatory storage folders. A simple BizSpec can remain one session with no additional coordination records. An optional Work Map appears only when several material strands make recovery difficult.

`Work Mode` is independent from Work Area. Supported modes include CONTINUE, DELEGATE, EXPLORE, REVIEW, CHALLENGE, IMPLEMENT, VALIDATE, RECOVER, SYNTHESIZE, and RETURN.

Options, review findings, challenges, and synthesis recommendations do not become canonical intent automatically.

## Current state and session provenance

```mermaid
flowchart LR
  S1[ChatGPT Session A] --> P[Agentic Brain]
  S2[ChatGPT Session B] --> P
  S3[Claude Session C] --> P
  S4[Coding Agent Session D] --> P
  P --> C[Current state]
  P --> H[Session / contribution history]
  P --> HO[Material handoff history]
```

`CURRENT.md` answers **what is true now**. Session/handoff history answers **which work surfaces contributed, what they changed, and where unfinished work may remain**.

## Knowledge lifecycle

```mermaid
flowchart LR
  C[Context\nTemporary] --> M[Memory\nRetained]
  M --> K[Knowledge\nValidated and organized]
  K --> W[Wisdom\nReusable guidance]
```

Not every conversation becomes memory, not every prompt becomes a durable handoff, and not every explored option becomes knowledge.

## Ownership boundary

- The user/organization owns the canonical workspace.
- The declared storage provider holds the canonical files.
- Brain protocols define how files are loaded, updated, reconciled, and handed off.
- Models/accounts are replaceable clients.
- Brain Session and Handoff IDs preserve portable provenance when provider chat IDs are missing.
- Human authorization governs access and protected changes.
