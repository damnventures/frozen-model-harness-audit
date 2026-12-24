import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "register" / "bets.json").read_text())
corrections = data["evidence_corrections"]
assert len(data["bets"]) == 179
assert corrections["source"]["integrated_audit_head"] == "a2e28066e125d50f5eedc97d8e16051722a1c1b3"
assert corrections["source"]["historical_bet_entries_modified"] is False

primary = corrections["primary_note_effect"]
equal = primary["equal_block"]
repeats = primary["repeat_sensitivity"]["equal_block_by_repeat"]
assert equal["repeats_retained"] == [1, 2, 3, 4]
assert math.isclose(sum(repeats) / 4, equal["estimate"], abs_tol=1e-12)
assert math.isclose(sum(repeats[:3]) / 3, primary["repeat_sensitivity"]["first_three_mean"], abs_tol=1e-12)
assert math.isclose(repeats[3] - sum(repeats[:3]) / 3, primary["repeat_sensitivity"]["fourth_minus_first_three"], abs_tol=1e-12)
assert primary["criterion"]["registered_conversion"].startswith("+4")
assert primary["criterion"]["descriptive_bound"] == "+2"
assert primary["criterion"]["descriptive_bound_is_registered_margin"] is False

assert equal["student_t_degrees_of_freedom"] == 24
for level, critical in ((90, 1.7108820799094275), (95, 2.0638985616280205)):
    expected = [equal["estimate"] - critical * equal["standard_error"], equal["estimate"] + critical * equal["standard_error"]]
    actual = equal[f"student_t_interval_{level}"]
    assert all(math.isclose(a, e, abs_tol=1e-8) for a, e in zip(actual, expected)), (level, actual, expected)

historical = primary["historical_inverse_variance_same_day"]
for level, critical in ((90, 1.6448536269514722), (95, 1.959963984540054)):
    expected = [historical["estimate"] - critical * historical["standard_error"], historical["estimate"] + critical * historical["standard_error"]]
    actual = historical[f"normal_interval_{level}"]
    assert all(math.isclose(a, e, abs_tol=1e-8) for a, e in zip(actual, expected)), (level, actual, expected)

secondary = corrections["secondary_diagnostics"]
early = secondary["early_mixed_variants"]
assert "not independent replications" in early["scope"]
assert early["early_run_scores"] == 700
assert early["b1b_cross_day"]["estimate"] == 5.5340433711465575
assert early["b1b_cross_day"]["game_bootstrap_90"] == [1.2536993076847394, 10.021926173865372]
assert early["b1b_cross_day"]["game_bootstrap_95"] == [0.5015989607324938, 10.912864219637907]
assert early["five_job_mixed_pool"]["estimate"] == 1.781056581045192
assert early["five_job_mixed_pool"]["game_bootstrap_90"] == [-1.611212599259664, 5.3331009085497305]
assert early["five_job_mixed_pool"]["game_bootstrap_95"] == [-2.25860395322527, 6.062714964653175]
assert early["without_b1b"]["estimate"] == 0.8428098835198504
assert early["without_b1b"]["game_bootstrap_90"] == [-2.700369163831131, 4.477771641510766]
assert early["without_b1b"]["game_bootstrap_95"] == [-3.353991829701247, 5.16940365480043]
candidates = secondary["candidate_source_availability"]
assert candidates["total_notes_on_plays"] == 200
assert candidates["plays_with_nonempty_candidate_pool"] == 180
assert candidates["delivered_note_evidence"] is False
assert candidates["request_payloads_and_invocation_times_available"] is False
for name, expected in {
    "first_action_3_sources": 0.18772841278212754,
    "first_action_6_sources": 0.014618196077296816,
    "one_minute_earlier_3_sources": -0.12271590917520223,
    "five_minutes_earlier_3_sources": 0.15964608873889943,
}.items():
    result = candidates["cutoffs"][name]
    assert math.isclose(result["spearman"], expected, abs_tol=1e-12), name
    assert result["leave_one_game_out"][0] <= result["spearman"] <= result["leave_one_game_out"][1], name

assert secondary["astra_replay"]["passes"] == 174
assert secondary["astra_replay"]["records"] == 217
assert secondary["astra_replay"]["distinct_cells"] == 122
assert secondary["astra_replay"]["shared_cells"] == 95
assert secondary["astra_replay"]["rescale_to_23_cells"] is False
assert secondary["terra"]["prediction_input_available"] is False
transfer = secondary["offline_factual_transfer"]
assert math.isclose(transfer["held_on_later_test"] / (transfer["held_on_later_test"] + transfer["failed_on_later_test"]), 0.7033377421613631, abs_tol=1e-12)

resources = corrections["resource_scope"]
assert resources["primary_session_annotations_above_tolerance"] == 197
assert resources["primary_action_associated_records_above_tolerance"] == 185
assert resources["reference_session_annotations_above_tolerance"] == 1
assert resources["reference_action_associated_records_above_tolerance"] == 0
assert resources["session_annotations_present"] + resources["missing_session_annotations"] == resources["total_exports"] == 775
assert math.isclose(resources["uncapped_observed_score_gap"], 35.737914286741386, abs_tol=1e-12)
assert math.isclose(resources["uncapped_zero_stopped_sensitivity_gap"], 17.5723967995355, abs_tol=1e-12)

grounding = corrections["note_action_grounding"]
assert grounding["cleared_notes"] == 741
assert grounding["stuck_notes"] == 178
assert grounding["time_ambiguous_cleared_notes"] == grounding["time_ambiguous_cleared_with_compatible_suffix"] == 28
assert grounding["stuck_notes_without_compatible_suffix"] == 7
assert grounding["one_second_slack_changes_unique_link_counts"] is False

chronology = corrections["chronology_eligibility_and_difficulty"]
assert chronology["dated_earliest"] == 126
assert chronology["dated_latest"] == 140
assert chronology["later_rows_with_dated_status_markers"] == chronology["later_rows"] == 29
assert chronology["primary_zero_offset_compatible"] is True
assert chronology["mercury_gate"]["control_handed_own_passes"] == [0, 2, 3]
assert chronology["mercury_gate"]["treatment_comparison_eligible"] is False
for name, association in chronology["difficulty_associations"].items():
    if isinstance(association, dict):
        assert association["leave_one_game_range"][0] <= association["spearman"] <= association["leave_one_game_range"][1], name

writeup = (ROOT / "paper" / "writeup.md").read_text()
assert len(writeup.split("## Abstract", 1)[1].split("## References", 1)[0].split()) <= 1500
print("evidence corrections PASS: primary arithmetic, intervals, scopes, register and writeup")
