import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "register" / "bets.json").read_text())
corrections = data["evidence_corrections"]
assert len(data["bets"]) == 179
assert corrections["source"]["integrated_audit_head"] == "6f2fe86dba01bf45193e451fd55ae851a064311d"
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
