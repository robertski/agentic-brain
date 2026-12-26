# Incremental patch experiment

This experimental Python standard-library tool performs **explicitly scoped**
local text edits with SHA-256 revision checks. It is not a Google Drive adapter,
a semantic impact engine, or a production multi-file transaction.

## Example

Create `request.json`:

```json
{
  "context": ["BIZSPEC INDEX", "002 - Another Domain"],
  "changes": [
    {"path": "BizSpecs/002.md", "find": "Status: Draft", "replace": "Status: Proposed"}
  ]
}
```

Then:

```sh
python tools/incremental_patch.py plan --root ./brain --input request.json --output plan.json
# Review plan and obtain approval from the authorised owner.
python tools/incremental_patch.py apply --root ./brain --input plan.json --approve
python -m unittest discover -s tests -p 'test_incremental_patch.py'
```

Choose a new output filename for each run. The tool refuses to overwrite an existing report or process two paths to the same file.

The planner reads only named target files. Each find string must match exactly
once. Apply verifies all baselines before writing, refuses changed revisions,
and reports final content verification. No request or plan grants product
approval by itself. Use `--approve` only after actual human approval.

## Limitations and next slice

- Impact detection and dependency discovery are currently **manual**.
- The tool cannot validate authority, permissions or business acceptance.
- Each replacement is staged and flushed beside its target. A crash can leave a temporary `.brain-*` file. Check the target before retrying.
- Use ordinary writable files in a private test folder. Replacement may change custom permissions or file metadata. Hard-linked targets are refused.
- There is no atomic multi-file commit or concurrent filesystem lock. Rollback is best effort. If it fails, compare every target with your backup.
- No Google Docs native revision-aware edit support yet.
- No benchmarks for 10, 100 or 500 BizSpecs yet.
- Preserve canonical Google Drive as source of truth. Use this on disposable
  local fixtures until an authorised connector adapter and reconciliation
  workflow are implemented.

The intended next slice adds an index-based impact candidate report,
followed by Google Drive revision-aware edits and realistic benchmarks.
