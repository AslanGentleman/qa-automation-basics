# Test Cases

## Login validation

| ID | Scenario | Expected result |
|---|---|---|
| TC-LOGIN-001 | Valid email and password | Login successful |
| TC-LOGIN-002 | Empty email | Error: Email is required |
| TC-LOGIN-003 | Empty password | Error: Password is required |
| TC-LOGIN-004 | Invalid email format | Error: Invalid email format |
| TC-LOGIN-005 | Password with fewer than 8 characters | Error: Password must have at least 8 characters |
| TC-LOGIN-006 | Wrong credentials | Error: Invalid credentials |

## Cart calculation

| ID | Scenario | Expected result |
|---|---|---|
| TC-CART-001 | Calculate one item total | Unit price multiplied by quantity |
| TC-CART-002 | Calculate cart without discount | Sum of item totals |
| TC-CART-003 | Calculate cart with discount | Discount applied correctly |
| TC-CART-004 | Negative unit price | ValueError |
| TC-CART-005 | Negative quantity | ValueError |
| TC-CART-006 | Invalid discount | ValueError |

## Bug report validation

| ID | Scenario | Expected result |
|---|---|---|
| TC-BUG-001 | Valid bug report | No errors |
| TC-BUG-002 | Short title | Title error |
| TC-BUG-003 | Invalid severity | Severity error |
| TC-BUG-004 | Invalid priority | Priority error |
| TC-BUG-005 | Less than two reproduction steps | Steps error |
| TC-BUG-006 | Missing expected/actual result | Required field errors |
