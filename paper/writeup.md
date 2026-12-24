# Machinery for Automated In-Context Continual Learning Through Notes: an audit of a frozen model on ARC-AGI-3
*Draft 9.1 (archive-evidence corrections, 2026-12-24). Kaggle Paper Track format, ≤ 1,500 words in the body. Historical register entries and raw exports are preserved; retrospective audits are labeled. Bracketed tags map to rows through register/tag-map.json.*

## Abstract
We present machinery for automated, in-context, continual learning: a loop that creates, tests and keeps a frozen model's learnings as notes. After each game the model writes a six-line note; a selector filters notes; a compiler assembles the context payload; an evaluator measures score change. The intended loop is automatic, but the archive does not independently establish preregistration for every read.

We ran it for twelve weeks on Qwen3.8-Flash-Next (125B MoE, W4A16) in the public Duck/Franzen harness, offline on one 96 GB GPU, with 179 register entries. Three scoped findings. (1) Across 25 observed games and two same-day blocks, retaining all four repeats, the equal-block note effect is −1.579678 RHAE (SE 1.355152; Student-t 24-df 90% [−3.898183,+0.738827], 95% [−4.376574,+1.217218]). The historical weighted same-day pool is −1.889877; the separate three-read pool including the cross-day first read is −0.21. The registered +4 conversion criterion was not met; +2 is descriptive, not a registered margin. (2) Post-hoc note similarity is low for the open model and higher on selected Sol second attempts, but shared text and run selection prevent a writer-capability attribution. (3) Budget-study scores rose 33→53→72 with more generated tokens; stopped-play sensitivity and counter scope qualify that dose–response. Above the line, selected, overlapping reads remain unresolved (+1.92, nominal 90% [−8.93,+12.77]).

## 1. The loop, and where it ran (F1)
Structure added to context can lift ARC-AGI-3 models (ARC Prize Foundation, 2026; Rodionov 2026a,b; Memento 3; Tycho; Twin; Kepler). Notes from a stronger model can lift a weaker model on that same game (Agno). Engram instead trains a small reader on fixed notes; here the reader stays frozen. Self-written harnesses gained +2.8 with an interval through zero (Lehmann and Vahdati 2026).

The parts are a writer, selector, compiler and evaluator. The register preserves criteria and outcomes, including misses; retrospective analyses and unresolved chronology are identified rather than retrospectively called preregistered. Bracketed tags cite register rows.

| | public LB (best entry) | form mean | training |
|---|---|---|---|
| Yi-Chia Chen (top, 43 entries) | 75.56 | undisclosed | undisclosed |
| Franzen | 38.85 | ≈ 26 | none |
| this submission | 30.07 | 25.7 (7 healthy) | none flown |

The budget-study reference is 10 streams and a nominal 158K generated tokens per game. Exact launch settings for the primary note pairs are unavailable. Above the archived 165,900-token tolerance, 197/400 primary session annotations and 185/400 action-associated records lie above it, versus 1/75 and 0/75 in three explicit 158K reference controls. These counters are neither a common enforced cap nor billable totals.

## 2. Do the notes reach the score? (F2)
The early cross-day B1b contrast is +5.534043 (game-bootstrap 90% [+1.253699,+10.021926], 95% [+0.501599,+10.912864]) [B1b]. The five early jobs mix note variants and one read/write-only job against shared C4/D4 controls, so they are not independent replications of one intervention. Their historical mixed pool is +1.781057 (90% [−1.611213,+5.333101], 95% [−2.258604,+6.062715]), falling to +0.842810 without B1b (90% [−2.700369,+4.477772], 95% [−3.353992,+5.169404]).

Two same-day four-pass blocks gave −0.304164 and −2.855192 [cards-same-day, cards-same-day-3]. Their historical inverse-variance pool is −1.889877 (SE 1.442398; normal 90% [−4.262411,+0.482657], 95% [−4.716926,+0.937171]). The primary equal-block estimate and intervals are in the abstract; leave-one-game-out estimates span [−2.027453,−0.958343]. Pooling all three reads, including the cross-day one, gives −0.21 (SE 1.27; 90% [−2.3,+1.9]), a different historical estimand. All intervals are conditional game-based summaries, not inference to independently initialized memory streams or new days.

Candidate-source availability proxies cover 180/200 plays: Spearman +0.187728 with three sources at first action, +0.014618 with six, −0.122716 with three one minute earlier, and +0.159646 with three five minutes earlier. The sign changes with timestamp composition. These are available-candidate profiles, not delivered-note evidence; the first action occurs after an opener could have been sent.

Retrospective equal-block repeat effects are +4.17447, +1.74762, +1.80846 and −14.04926; the first-three mean is +2.57685 and fourth-minus-first-three is −16.62611. Repeat events overlap and labels differ in entry time, service time and note availability. These are sensitivity descriptions; all four repeats remain in the primary estimate.

The primary archives contain 741 cleared and 178 stuck note rows. Unique source-play links matching a proper action suffix number 348/359 and 344/354 for cleared notes, and 23/25 and 21/22 for stuck notes. All 28 time-ambiguous cleared notes have a compatible suffix; seven stuck notes have none. This supports source grounding of stored action fields. It does not establish delivered prompt content, prose correctness, action order, or that a suffix alone clears a level from reset. Request traces are unavailable.

One-pass MiMo and Mercury results are secondary (−0.14, SE 2.06; +0.61, SE 1.16) [mimo-cards, mercury3-cards-25]. Post-hoc similarity ratios (Jaccard/TF-IDF) are 1.13/1.36 over 11,087 eligible notes in other mirrors and 1.19/1.47 over 741 own-note-arm notes; selected Sol second-attempt notes give 2.60/3.65 over 333 [writer-consistency]. Notes can share runs or earlier text; agreement is not accuracy or an isolated model effect.

For Sol, seven complete November 1 pairs average +1.681591; the two complete pairs whose cold run did not win average +55.315468, a selected two-game sensitivity. The historical pool is +1.920068 with nominal 90% [−8.930173,+12.770310], assuming independence despite overlapping games and follow-up selection; the five-game cold source is missing [sol-samegame, sol-headroom, sol-rep]. The tn36 0/7→7/7 observation is an anecdote: subsequent cold and noted runs all won, and the repeat bar was documented after launch.

## 3. What converts below the line: generated-token exposure (F3)
Separate budget studies read 33, 53 and 72 RHAE at 1×, 1.7× and 3.7× generation. The 1.7× pairs gave +19.25 (SE 5.41) and +13.04 (SE 5.19) [budget-2x, budget-2x-rep]; the 0.54× cut gave −19.25 (SE 4.51) [budget-half-sameday]. The uncapped pair's observed +35.74 (SE 5.75) becomes +17.57 when its 11 wall-stopped plays are assigned zero, a handling sensitivity rather than a completed-run estimate [budget-pair]. Mercury and MiMo doubling reads are secondary and do not establish a general cross-model law.

Archived action/session generation ratios for the primary note blocks run in opposite directions (1.031/1.044 and 0.953/0.951), so fixed nominal budgets do not prove identical realized compute. Final generation and uncached-input fields are zero-filled and cannot establish zero usage. Register prices and provider usage are approximate provenance, not reconciled invoices.

## 4. The gate: a diagnostic with denominators (F4)
The replay diagnostic asks for a program predicting held-out transitions and counts a pass at least 20 points above nothing-changes. In 23 matched saved records, Sol, Flash-Next without reasoning and MiMo without reasoning pass 16, 1 and 4; two actual held-out denominators are 18 and 6. On the 21 records with 20 transitions, they pass 14, 0 and 3 [screen23]. Terra's registered 20/23 lacks its prediction input file. Astra's 174/217 passes cover 122 distinct cells with 95 shared cells, so they are not rescaled to a 23-cell score. Saved records do not re-execute model-authored programs. Completed archived screens report no pass below $5 per million output tokens; this is a diagnostic at recorded caps, not a general capability law. Handed-rule predictor writing is not a test of applying a prose lesson during play [R2].

## 5. The evaluator: chronology and secondary limits
The section-date table covers rows 1–150: 126 have dated earliest and 140 dated latest entries; all 29 later rows have dated status markers. These are archive statements, not independent registration proof. Row 150's three-arm amendment followed its cold start; row 151's bar followed launch; the MiMo writer filing order is unresolved. Mercury's control/handed/own scores are 0/2/3, but the required 6–10 control band failed, voiding treatment comparisons [mercury3].

Exploratory difficulty associations with equal-block effects are weak: Spearman 0.085610 for earlier-control headroom, 0.091574 for median reference actions and 0.036161 for total reference actions. Leave-one-game ranges are respectively [−0.001305,+0.178121], [+0.000870,+0.234015] and [−0.079148,+0.113068]; they describe fixed-roster sensitivity, not sampling intervals.

## 6. The flown submission: the loop starts empty on hidden games
franzen-b1b v1 (30.07) uses Franzen's Milestone 2 notebook plus notes written on hidden games and compiled at session start and drains; no public-game note is carried in. The notebook targets a 131,072-token context, a 12,288-token reader limit and at most 240 writer-output tokens with thinking disabled. It is not proof of the four primary runs' launch configuration. Serve deltas (+7.85, SE 3.65 on a pod) gave no healthy draw on the box. Seven healthy stock-serve draws averaged 25.7.

## 7. Scope and release
One frozen model, one harness, one benchmark; one to four passes per arm; fourteen hidden draws. Register, patches, instruments, notes corpus and notebook are released (MIT, CC BY 4.0). Primary request traces, exact primary launch settings, per-arm invoices, Terra prediction inputs, the five-game cold source, delivered-note payloads and reset-from-suffix evidence remain unavailable. No causal note-delivery, common-cap, billing, or new-stream claim is made without them.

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
