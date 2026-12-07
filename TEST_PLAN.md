# QA Engineer Assignment – Test Plan

## 1. Project Overview

**Application:** Sauce Demo  
**Application URL:** https://www.saucedemo.com/  
**Testing Type:** Functional Testing, Negative Testing, Edge Case Testing, UI Automation  
**Automation Framework:** Playwright with Python and Pytest

### Objective

To validate the Sauce Demo e-commerce checkout workflow and ensure users can successfully purchase products while the application correctly handles invalid inputs, cart operations, pricing calculations and navigation.

## 2. Scope of Testing

The following functionalities are covered:

- Product selection
- Add and remove products from cart
- Cart validation
- Checkout information validation
- Checkout order overview
- Price and tax calculation
- Order confirmation
- Checkout navigation

## 3. Main Testing Risks

Risk ID Description Business Impact
R01 Products are not added to cart Purchase failure
R02 Incorrect cart quantity Incorrect order
R03 Product price mismatch Billing discrepancy
R04 Missing customer information validation Invalid checkout
R05 Incorrect order total Financial discrepancy
R06 Checkout completion failure Customer cannot purchase
R07 Cart contents lost during navigation Poor user experience
R08 Order confirmation not displayed Customer uncertainty
R09 Invalid checkout navigation Workflow integrity
R10 Logout does not end session correctly Session security concern

## 4. Test Cases – Priority Order

| Test ID | Scenario                                     | Priority | Automation |
| ------- | -------------------------------------------- | -------- | ---------- |
| TC01    | Successful checkout with one product         | P1       | Yes        |
| TC02    | Checkout with multiple products              | P1       | Yes        |
| TC03    | First name left empty                        | P1       | Yes        |
| TC04    | Last name left empty                         | P1       | Yes        |
| TC05    | Postal code left empty                       | P1       | Yes        |
| TC06    | Cart contents match checkout overview        | P1       | Yes        |
| TC07    | Remove product before checkout               | P1       | Yes        |
| TC08    | Cancel checkout and return to inventory      | P2       | Yes        |
| TC09    | Validate subtotal, tax and total calculation | P1       | Yes        |
| TC10    | Navigate back and verify cart consistency    | P2       | Yes        |

## 5. Detailed Test Scenarios

### TC01 – Successful Checkout

**Precondition:** User is logged in.

Steps:

1. Add a product to the cart.
2. Open the shopping cart.
3. Click Checkout.
4. Enter valid customer information.
5. Click Continue.
6. Verify order overview.
7. Click Finish.

Expected Result: Order confirmation page should appear.

### TC02 – Multiple Product Checkout

Steps:

1. Add multiple products.
2. Navigate to cart.
3. Proceed to checkout.
4. Complete the checkout process.

Expected Result: All selected products should appear in the order summary.

### TC03 – Empty First Name

Steps:

1. Navigate to checkout.
2. Leave first name empty.
3. Enter last name and postal code.
4. Click Continue.

Expected Result: First-name validation message should appear.

### TC04 – Empty Last Name

Steps:

1. Navigate to checkout.
2. Enter first name.
3. Leave last name empty.
4. Enter postal code.
5. Click Continue.

Expected Result: Last-name validation message should appear.

### TC05 – Empty Postal Code

Steps:

1. Navigate to checkout.
2. Enter first and last name.
3. Leave postal code empty.
4. Click Continue.

Expected Result: Postal-code validation message should appear.

### TC06 – Cart and Checkout Consistency

Steps:

1. Add two products.
2. Open cart.
3. Record product names and prices.
4. Proceed to checkout overview.

Expected Result: Checkout overview should contain the same selected products and prices.

### TC07 – Remove Product

Steps:

1. Add two products.
2. Open cart.
3. Remove one product.

Expected Result: Removed product should no longer appear in the cart.

### TC08 – Cancel Checkout

Steps:

1. Add a product.
2. Navigate to checkout information.
3. Click Cancel.

Expected Result: User should return to inventory.

### TC09 – Price Calculation

Steps:

1. Add products to cart.
2. Navigate to checkout overview.
3. Verify item subtotal.
4. Verify tax.
5. Verify final total.

Expected Result: Final total should equal subtotal plus tax.

### TC10 – Navigation and Cart Consistency

Steps:

1. Add products to cart.
2. Navigate through checkout.
3. Navigate back to inventory using the available navigation control.
4. Open cart again.

Expected Result: Previously selected cart products should remain consistent.

## 6. Automation Strategy

Playwright with Python and Pytest will be used for automated regression testing.

Reasons for automation:

1. Repeated execution of critical checkout scenarios.
2. Faster regression testing.
3. Consistent validation of expected results.
4. Reduced manual testing effort.
5. Easy integration with CI/CD pipelines.

## 7. Entry Criteria

- Application is accessible.
- Valid test account is available.
- Playwright environment is configured.
- Test scenarios are reviewed.

## 8. Exit Criteria

- All planned test cases have been executed.
- Actual results are recorded.
- Failed tests are investigated.
- Identified defects are documented.
- Automation results are available.

## 9. Test Environment

| Component            | Technology         |
| -------------------- | ------------------ |
| Operating System     | Windows 11         |
| Programming Language | Python 3.13        |
| Automation Tool      | Playwright         |
| Test Framework       | Pytest             |
| IDE                  | Visual Studio Code |
| Version Control      | Git and GitHub     |

## 10. Conclusion

This test plan focuses on validating the critical Sauce Demo checkout workflow using risk-based testing.

Automated tests will cover positive, negative and edge scenarios to ensure reliable checkout functionality and support future regression testing.
