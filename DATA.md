# Data

Assembled 2026-11-08 by runs/lib/build_release.py from the campaign tree (no history).

- paper/: the writeup, the companion (PDF + markdown), references, figures and the figure script's output.
- register/: bets.json (179 historical entries plus the current `evidence_corrections` object), the archive section-date index, and the private-board forecast filed before the reveal.
- instruments/: the readers (RHAE paired read, capped pair read, thinking signature, failure anatomy), the replay probe, the figure, log and companion builders, and the patch fixtures.
- patches/: the declared changes as diffs (v41 allocation, v42 provenance, v43 stagger, v44 prose) plus the hosted-pair launcher and arm env files.
- probe/: every replay-probe output (per cell: program, shown/held-out exactness, baselines, tokens, timing).
- notebook/: the flown kernel source (franzen-b1b v7) with its Kaggle metadata.
- reads/: benchmark.json of every pod mirror (110 runs) and every hosted read; the per-game RHAE every pair number is computed from.

Files above GitHub's size limit are not in this tree and are published as release assets:
- `transitions-3.jsonl` (503 MB release asset; pass its path via `--transitions`)

Not released: the operator journal, plans, internal records and full request traces. The integrated audit could not use primary request traces, exact primary launch settings, per-arm invoices, Terra prediction inputs, the five-game Sol cold source, delivered-note payloads or reset-from-suffix evidence because they were unavailable. Raw historical exports and bet entries are unchanged by the evidence corrections.
