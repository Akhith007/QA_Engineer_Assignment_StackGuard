# AI Usage Notes

## AI Tool Used

ChatGPT

## How AI Was Used

1. Prepared the initial checkout test plan.
2. Assisted in designing the Playwright Python automation framework.
3. Helped implement Page Object Model classes.
4. Suggested positive and negative test scenarios.
5. Assisted in creating API automation using Requests and Pytest.
6. Helped troubleshoot test execution failures.

## Example of AI Correction

AI initially suggested that clicking Cancel during
checkout would navigate directly to the inventory page.

During execution, the actual application navigated
to the cart page.

I investigated the behavior, corrected the test
expectation, and added an assertion to verify that
the selected product remained in the cart.

## Human Verification

All generated code was executed and validated.
Test results and application behavior were
checked before accepting changes.
