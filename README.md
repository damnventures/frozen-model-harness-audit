# Machinery for Automated In-Context Continual Learning Through Notes

Automatic inference-time writing of four-field notes at level clear or stall, with recency-, level- and space-aware rendering. Offline, human-launched and human-read evaluations measure score outcomes on ARC-AGI-3. Entry to the ARC Prize 2026 Paper Track (Kaggle), Cultured Computer, November 2026; evidence corrections applied December 2026.

Handed structure can multiply a frontier model's ARC-AGI-3 score. This audit asks what it does for a frozen open model (Qwen3.8-Flash-Next, W4A16) offline on one 96 GB GPU in the public Duck/Franzen harness. The registered three-read note pool is −0.21 ± 1.27 RHAE (90% [−2.3,+1.9]); the three-family same-day pool is −0.33 [−1.7,+1.0]. The equal-block analysis is a rounded retrospective sensitivity with all four repeats retained. Flash-Next budget elasticities, seeded note similarity, replay diagnostics, resource counters and register chronology are separately scoped in the manuscript and `register/bets.json` under `evidence_corrections`.

## What is here

- `paper/` — the Kaggle writeup (`writeup.md`, the body ≤ 1,500 words), the companion (`companion.pdf`, `companion.md`: the long form, the equivalence study, the lab framing, and appendices A to H including the full register), the figures with their captions and the script that draws them, and the references.
- `register/` — `bets.json`: 179 historical entries with bars, numbers and reads, plus the `evidence_corrections` object for current manuscript claims; `prereg-log.md`: an archive section-date index, not independent proof of registration; `board-forecast-2026-10-28.md`: the private-leaderboard forecast filed before the reveal; `tag-map.json`: the writeup's short tags → register ids.
- `instruments/` — the readers: `rhae_pair_read.py` (paired RHAE read over `reads/`), `pair_cap_read.py`, `thinking_signature.py`, `failure_read.py`, `wm_replay_probe.py` (the capability probe), `writer_consistency_read.py` (same-level vs different-level note similarity), the log and companion builders, and the patch tests.
- `patches/` — the declared harness changes as diffs, the hosted-pair launcher, and the arm environment files.
- `probe/` — every replay-probe output, one JSON line per cell. The 23-cell transition set (`transitions-3.jsonl`, 503 MB) is attached to this repository's release as an asset.
- `reads/` — `benchmark.json` of every pod mirror and hosted read: the per-game numbers every pair in the paper is computed from; and `cross_game_cards.jsonl`, the model's own notes per cleared level, where a mirror wrote them.
- `notebook/` — the flown Kaggle kernel (`franzen-b1b-v7.ipynb`) with its metadata.

`DATA.md` describes the layout and unreleased evidence. Primary request traces, exact primary launch settings and per-arm invoices were unavailable to the integrated archive audit.

## Reproduce a number

A pair read: `python3 instruments/rhae_pair_read.py reads/<arm mirror> reads/<control mirror>` prints the historical paired RHAE difference with its standard error. The registered pools, three-family result and retrospective equal-block sensitivity are recorded in `register/bets.json` under `evidence_corrections.primary_note_effect`. The capability probe: download `transitions-3.jsonl` from the release, then `python3 instruments/wm_replay_probe.py --help`. The writer read: `python3 instruments/writer_consistency_read.py reads/<mirror> [reads/<mirror> ...]` over the `cross_game_cards.jsonl` files released beside each mirror's `benchmark.json`; `bash instruments/writer_consistency_paper.sh` prints the historical similarity reads from the exact sets. Bracketed tags map through `register/tag-map.json` to historical rows; the correction object controls their current interpretation.

## Rebuild released artifacts

From the repository root, run `python3 paper/figures/paper_figures_v9.py` and `python3 instruments/card_squares.py` for the figures. Build the PDF with `python3 instruments/build_companion.py` using an environment that provides Python-Markdown and Chrome; `CHROME` can select the browser. The PDF builder reads the current `paper/companion.md` and injects `register/prereg-log.md`.

Regenerate the archive section-date index with `python3 instruments/prereg_log.py --book /path/to/section-stamped-book.md`. The original book is not released; the script defaults to the released register and `register/prereg-log.md`, and `--output` supports a non-destructive check.

## Licence

Code: MIT. Documents, figures and data: CC BY 4.0. See `LICENSE` and `NOTICE`.
