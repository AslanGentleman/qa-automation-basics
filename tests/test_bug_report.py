from qa_basics.bug_report import BugReport, validate_bug_report, is_valid_bug_report


def make_valid_report():
    return BugReport(
        title="Main menu freezes when opening Options",
        severity="High",
        priority="High",
        steps_to_reproduce=[
            "Launch the game",
            "Open Options from Main Menu",
            "Switch tabs quickly"
        ],
        expected_result="Options menu should remain responsive.",
        actual_result="The game freezes and the player cannot return to the menu."
    )


def test_valid_bug_report_has_no_errors():
    report = make_valid_report()

    assert validate_bug_report(report) == []
    assert is_valid_bug_report(report) is True


def test_bug_report_requires_descriptive_title():
    report = make_valid_report()
    report.title = "Bug"

    errors = validate_bug_report(report)

    assert "Title must have at least 8 characters" in errors
    assert is_valid_bug_report(report) is False


def test_bug_report_rejects_invalid_severity():
    report = make_valid_report()
    report.severity = "Blocker"

    errors = validate_bug_report(report)

    assert "Invalid severity" in errors


def test_bug_report_rejects_invalid_priority():
    report = make_valid_report()
    report.priority = "Urgent"

    errors = validate_bug_report(report)

    assert "Invalid priority" in errors


def test_bug_report_requires_at_least_two_steps():
    report = make_valid_report()
    report.steps_to_reproduce = ["Launch the game"]

    errors = validate_bug_report(report)

    assert "At least two steps to reproduce are required" in errors


def test_bug_report_requires_expected_and_actual_results():
    report = make_valid_report()
    report.expected_result = ""
    report.actual_result = ""

    errors = validate_bug_report(report)

    assert "Expected result is required" in errors
    assert "Actual result is required" in errors
