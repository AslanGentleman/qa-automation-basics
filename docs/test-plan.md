# Test Plan - QA Automation Basics

## Objective

Validate core business rules for three simple modules:

- Login validation
- Cart calculation
- Bug report validation

## Scope

### In scope

- Positive tests
- Negative tests
- Boundary tests
- Data validation tests

### Out of scope

- Real browser automation
- Database testing
- API testing
- Performance testing

## Test strategy

The project uses Pytest to validate individual functions. Each test checks a specific behavior and uses clear assertions.

## Risks

- This is a beginner project and does not represent a complete production system.
- The test scenarios are intentionally simple for learning and portfolio purposes.

## Exit criteria

- All automated tests pass.
- Test names clearly describe expected behavior.
- README explains how to run the project.
