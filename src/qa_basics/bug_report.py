from dataclasses import dataclass


VALID_SEVERITIES = {"Critical", "High", "Medium", "Low"}
VALID_PRIORITIES = {"High", "Medium", "Low"}


@dataclass
class BugReport:
    title: str
    severity: str
    priority: str
    steps_to_reproduce: list[str]
    expected_result: str
    actual_result: str


def validate_bug_report(report: BugReport) -> list[str]:
    """Return a list of validation errors for a bug report."""
    errors = []

    if not report.title or len(report.title.strip()) < 8:
        errors.append("Title must have at least 8 characters")

    if report.severity not in VALID_SEVERITIES:
        errors.append("Invalid severity")

    if report.priority not in VALID_PRIORITIES:
        errors.append("Invalid priority")

    if not report.steps_to_reproduce or len(report.steps_to_reproduce) < 2:
        errors.append("At least two steps to reproduce are required")

    if not report.expected_result or not report.expected_result.strip():
        errors.append("Expected result is required")

    if not report.actual_result or not report.actual_result.strip():
        errors.append("Actual result is required")

    return errors


def is_valid_bug_report(report: BugReport) -> bool:
    return len(validate_bug_report(report)) == 0
