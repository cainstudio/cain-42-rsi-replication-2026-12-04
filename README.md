# CAIN-42 — clean-copy replication, 6/6

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

Six published repositories were cloned fresh from GitHub into temporary directories, then each ran **its own verifier**:

| Repo | Verifier | Result |
|---|---|---|
| cain-42-arc-scoring-bug | verify_offline.py | PASS |
| cain-42-arc-results-ledger | verify_ledger.py | PASS |
| cain-42-rsi-capacity | verify_offline.py | PASS |
| cain-42-rsi-capacity-scaling | verify_offline.py | PASS |
| cain-42-arc-near-miss | verify_offline.py | PASS |
| cain-42-trinity-audits | verify_trinity.py | PASS |

**6/6.** `REPORT.json` records each commit SHA and the tail of each verifier output; `verify_offline.py` re-checks the report.

## What this proves

- The artifacts are not dependent on this host's working directory; a clean clone runs.
- The corrected ARC scoring (buggy 0, fixed 29), the capacity results, the near-miss counts and the trinity audits re-verify.

## What it does not prove

- **Not an external review.** Same team, same code; this is record-level replication.
- The verifiers are the studies' own; they do not re-train models or re-run the Anthropic calls.
- 0 external attestations; no customer workload; no AGI claim.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
