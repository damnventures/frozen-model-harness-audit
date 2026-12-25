# Machinery for Automated In-Context Continual Learning Through Notes: an audit of a frozen model on ARC-AGI-3
*Draft 9.2 (aligned evidence corrections, 2026-12-25). Kaggle Paper Track format, ≤ 1,500 words in the body. Historical register entries and raw exports are preserved; retrospective analyses are labeled. Every number traces to a register row (`register/bets.json`) or a figure; bracketed tags map through `register/tag-map.json`.*

## Abstract
We present machinery for automated, in-context, continual learning through notes. At inference time, an automatic loop writes four-field notes at level clear or stall, stores them, and renders them under recency, level and space rules. Offline evaluation uses human-launched runs and human-read score comparisons against controls. Systems that learn from their own notes (Reflexion, ExpeL, AutoGuide, ACE) assume that a written note belongs in the context payload. A learning can overfit, so the archive evaluates whether notes convert to action and score rather than treating note presence as learning.

We ran it for twelve weeks on Qwen3.8-Flash-Next (125B MoE, W4A16) in the public Duck/Franzen harness, offline on one 96 GB GPU, with about twelve thousand notes written and the loop live on hidden games. The register contains 179 entries, including misses and unlaunched designs. Three insights. (1) The registered three-read note pool is −0.21 ± 1.27 RHAE (90% [−2.3,+1.9]); the three-family same-day pool is −0.33 [−1.7,+1.0]. The filed stopping rule excluded +2 and closed the channel; this was not an equivalence margin. A replay diagnostic separates saved records, with no completed archived screen below $5 per million output tokens passing. (2) Post-hoc similarity is low for Flash-Next and higher for selected Sol second attempts seeded with earlier notes: evidence of seeded reproduction, not independent writer generalisation. (3) On Flash-Next, scores rose 33→53→72 with generated-token exposure, with diminishing elasticities and an uncapped sensitivity. Sol's own-note outcome remains unresolved (+1.9 ± 6.6 nominal; overlapping, selected reads).

## 1. The loop, and where it ran (F1)
Structure added to context can lift ARC-AGI-3 models (ARC Prize Foundation, 2026; Rodionov 2026a,b; Memento 3; Tycho; Twin; Kepler). Notes from a stronger model can lift a weaker model on that same game (Agno). Engram instead trains a small reader on fixed notes; here the reader stays frozen, and guidance must become action. Self-written harnesses gained +2.8 with an interval through zero (Lehmann and Vahdati 2026).

The inference-time parts are a writer, a note store and a compiler. The compiler selects and renders stored notes by recency, level and available space; retention is not score-gated at runtime. Offline evaluation compares outcomes with a control where available, using filed criteria where preregistration is claimed. Misses and unlaunched designs stay in the register. Bracketed tags cite released rows.

| | public LB (best entry) | form mean | training |
|---|---|---|---|
| Yi-Chia Chen (top, 43 entries) | 75.56 | undisclosed | undisclosed |
| Franzen | 38.85 | ≈ 26 | none |
| this submission | 30.07 | 25.7 (7 healthy) | none flown |

Flash-Next was served W4A16 on one RTX PRO 6000. Explicit budget studies used 10 streams and a nominal 158K generated tokens per game. The four-pass note pairs averaged about 180K recorded session tokens per play; exact primary launch settings are unavailable, so 180K is an observed average, not a cap.

## 2. Do the notes reach the score? (F2)
The intervention is the model's own notes about games just played, included at the start of later play. The first cross-day read gave +5.5 ± 2.7 RHAE [B1b]. Two same-day four-pass replications gave −0.3 ± 2.3 and −2.9 ± 1.8 [cards-same-day, cards-same-day-3]. Their registered pool with the first read is −0.21 ± 1.27 (90% [−2.3,+1.9]). The filed stopping rule interpreted exclusion of +2 as closing the channel; +2 was not a formal equivalence margin, and the separate +4 conversion criterion was not met. A retrospective equal-block sensitivity over 25 games, two same-day blocks and all four repeats gives −1.58 (SE 1.36; 90% [−3.90,+0.74]), not a replacement for the registered pool.

MiMo V2.6 Flash and Mercury 3 read −0.1 ± 2.1 and +0.6 ± 1.2 over 25 games [mimo-cards, mercury3-cards-25]. The historical inverse-variance pool with the Qwen same-day reads is −0.33 (SE 0.83; 90% [−1.7,+1.0]). These are conditional fixed-roster summaries, not inference to independently initialized memory streams or new days.

Mechanism evidence is run-specific: B1b's first action followed the note on 62% of coin-flip levels against 50.7% and 48.7% controls. The first primary pair verified cards in 12/12 pass-1 openers; the second verified arm note files. Primary request traces and delivered payloads are unavailable. External rulebook, earlier-seed and stronger-writer note comparisons did not improve score [O1, B1d, P3]; B1d was −8.61, and delivery and eligibility differ by row.

The post-hoc writer analysis is a diagnostic, not a causal explanation. Over 11,087 eligible notes in other mirrors, Flash-Next's same-level/different-level Jaccard and TF-IDF ratios are 1.13/1.36; in the two four-pass own-note arms (741 notes), 1.19/1.47. Selected Sol second attempts with their first note in view give 2.60/3.65 over 333 [writer-consistency]. Shared text and run selection prevent an independent writer-generalisation or score-mechanism attribution; agreement is not accuracy.

Sol's historical own-note pool is +1.9 ± 6.6, nominal 90% [−8.9,+12.8] [sol-samegame, sol-headroom, sol-rep]. It assumes independence despite overlapping games and follow-up selection; the five-game cold source is missing. On tn36, Sol cold cleared 0/7 and its noted second attempt 7/7; the next day both arms won, making this an anecdote, not an average effect.

## 3. On Flash-Next: generated-token exposure (F3)
With more generated tokens, Flash-Next scored 33, then 53 (1.7×), then 72 (3.7×). Elasticity was 0.83 [0.63,1.01] at 1.7× (+19.3 ± 5.4) [budget-2x], replicated on a second day (+13.0 ± 5.2; elasticity 0.48) [budget-2x-rep]; 0.53 [0.37,0.75] at 3.7× (observed +35.7 ± 5.8) [budget-pair]; and 1.01 for the same-day 0.54× cut (−19.3 ± 4.5) [budget-half-sameday]. Assigning zero to the uncapped pair's 11 wall-stopped plays lowers +35.7 to +17.6, a handling sensitivity rather than a completed-run estimate. The first pair measured the rate. All three later score contrasts landed inside their filed score bands. The raw first-day elasticity point was 0.82498, above the filed 0.3–0.8 band, although its 90% interval overlaps the band; the second-day 0.48 was inside. The pattern is steep below the base budget and diminishing above. Neither second-model pair tests this Flash-Next result [budget-mercury, mimo-budget]: Mercury's doubled arm averaged 148K action-generated tokens (maximum 158K), and analyzer failures ended 13 of MiMo's 25 doubled games.

## 4. The gate: a replay diagnostic (F4)
The replay test asks for a program predicting held-out transitions from 20 shown transitions and counts a pass at least 20 points above nothing-changes; the filed bar is 8 of 23 cells. In 23 matched saved records, Sol, Flash-Next without reasoning and MiMo without reasoning pass 16, 1 and 4; two actual held-out denominators are 18 and 6. On the 21 records with 20 transitions, they pass 14, 0 and 3 [screen23]. Terra's registered 20/23 lacks its prediction input [screen24-terra]. Six open models write programs on 18–23 cells. Completed archived screens report no pass below $5 per million output tokens; this is a diagnostic at recorded caps, not a general capability law. Astra's 174/217 passes cover 122 distinct cells with 95 shared cells and are not rescaled. Handed-rule predictor writing is not a test of applying a prose lesson during play [R2].

## 5. Offline evaluation: checking our own measuring
Seven capped controls over five days spread sd 2.9 RHAE [day-effect], so controlled reads use their own comparison; a four-pass pair reads to ±2.3 [cards-same-day]. Preregistration is claimed only for criteria filed with compatible chronology, including the primary note pairs and budget reads. Named exceptions are the post-hoc writer analysis, retrospective equal-block and repeat analyses, row 150's amendment after cold start, row 151's Sol bar after launch, and unresolved MiMo writer filing order. Mercury's control scored 0, outside the required 6–10 band, voiding its handed/own treatment comparisons [mercury3]. Leaderboard values are best-of-N (Singh et al., 2025); a private-board forecast was filed before reveal [board-forecast].

## 6. The flown submission: the loop starts empty on hidden games
franzen-b1b v1 (30.07) uses Franzen's Milestone 2 notebook plus notes written on hidden games and compiled at session start and drains; no public-game note is carried in. The notebook targets a 131,072-token context, a 12,288-token reader limit and at most 240 writer-output tokens with thinking disabled; these do not establish the primary runs' launch configuration. Serve deltas (+7.85, SE 3.65 on a pod) gave no healthy draw on the box. Seven healthy stock-serve draws averaged 25.7.

## 7. Scope and release
One frozen model, one harness, one benchmark; one to four passes per arm; fourteen hidden draws. Retrospective repeat effects average +2.6 for the first three and −14.0 for the fourth. Across both fourth repeats, the note arm used an observed 19.32% fewer action-generated tokens than control; scheduling, service time and note availability confound this contrast, and all repeats remain in the estimates. Released: `register/bets.json` (179 entries), `register/prereg-log.md`, patches, instruments, notes corpus and notebook (MIT, CC BY 4.0). Primary request traces, exact launch settings, per-arm invoices, Terra prediction inputs and the five-game Sol cold source remain unavailable.

## References (not counted)
- Shinn, N., et al. Reflexion: Language Agents with Verbal Reinforcement Learning. arXiv:2303.11366 (2023).
- Zhao, A., et al. ExpeL: LLM Agents Are Experiential Learners. arXiv:2308.10144 (2023).
- Fu, Y., et al. AutoGuide: Automated Generation and Selection of Context-Aware Guidelines for Large Language Model Agents. arXiv:2403.08978 (2024).
- Zhang, Q., et al. Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models. arXiv:2510.04618 (2025).
- ARC Prize Foundation. ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence. arXiv:2603.24621 (2026). The benchmark and the RHAE score.
- ARC Prize Foundation. Verified results, standard vs provider-adapter harness (X posts and results page, Sep–Oct 2026): GPT-6 Astra 62.7 vs 99.9; GPT-6.1 Sol 52.7 vs 96.4; Gemini 4 Argon 49.8 vs 97.3.
- Rodionov, S. (2026a). Executable World Models for ARC-AGI-3 in the Era of Coding Agents. arXiv:2605.05138. [EWM]
- Rodionov, S. (2026b). Do Coding Agents Need Executable World Models, Simplification, and Verification to Solve ARC-AGI-3? arXiv:2607.15439 (rev. 27 Aug).
- Model cards: Qwen3.8-Flash-Next (Qwen, 2026); Mercury 3 (Inception, 2026); MiMo V2.6 Flash (Xiaomi, 2026); DeepSeek V4.1 Flash (DeepSeek, 2026), all via OpenRouter.
- Zhao, H., Yu, Z., He, Z., Fang, M., Tutunov, R., Bou-Ammar, H., Luo, W., Wang, J. Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks. arXiv:2610.11794 (2026).
- Lehmann, J., Aioanei, A., Vahdati, S. Tycho: Active Abstraction with Programmatic World Models for ARC-AGI-3. arXiv:2607.28287 (2026).
- Skoutnev, A., Acharya, K., Longhitano, G., Udell, M., Ellis, K., Drori, I. Twin: Playing an Unknown Game with a Test-Time Digital Twin. arXiv:2608.14490 (2026).
- Kepler: Auditable World Models for ARC-AGI-3. arXiv:2610.00834 (2026).
- Lehmann, J., Vahdati, S. Can LLMs Improve Their Own Harness? A Controlled Study on ARC-AGI-3. arXiv:2610.30499 (2026).
- Agno. arc-agi-arcade. https://github.com/agno-agi/arc-agi-arcade and https://www.agno.com/blog/arc-agi-arcade (2026).
- Tufa Labs. The Duck harness. https://www.tufalabs.ai/research/duck-harness/ and https://github.com/Tufalabs/duck-harness (2026).
- Franzen, D. ARC-AGI-3 Milestone 2: Building on the Duck Harness (write-up and notebook, 2026). The frozen-model baseline this audit runs on.
- Singh, S., et al. The Leaderboard Illusion. arXiv:2504.20879 (2025).
- Engram. Learning in a world of notes (blog post, 4 Nov 2026). https://engram.com/blog/learning-in-a-world-of-notes. Fixed notes written by a stronger writer; a small reader (Qwen 3.8 27B, GLM-5.3-Flash) trained by RL with LoRA; no intervals reported.
