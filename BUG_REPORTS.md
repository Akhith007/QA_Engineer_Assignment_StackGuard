# Sauce Demo – Bug Reports

**Application:** https://www.saucedemo.com/  
**Test Account:** `problem_user`  
**Password:** `secret_sauce`  
**Test Type:** Exploratory Testing  
**Browser:** Chromium  
**Environment:** Windows 11

---

## BUG-001: All product cards display the same incorrect dog image

**Bug ID:** BUG-001  
**Module:** Inventory / Product Listing  
**Severity:** Medium  
**Priority:** P2  
**Status:** Observed – Requires final evidence attachment

### Steps to Reproduce

1. Open https://www.saucedemo.com/.
2. Log in using `problem_user`.
3. Navigate to the inventory page.
4. Inspect the images displayed on the product cards.
5. Open an individual product by clicking its title.
6. Compare the product image on the details page with the inventory thumbnail.

### Expected Result

Each product card should display the correct image corresponding to its product name and description.

### Actual Result

All product cards display the same dog image, regardless of the product name.

When an individual product is opened, its actual product image and product description is not displayed correctly.
![Bug 1](./reports/Bug1.png)
![Bug 1-1](./reports/Bug1-1.png)
![Bug1-2](./reports/Bug1-2.png)

### Bug 1

Incorrect product images can confuse customers and negatively affect product selection and user experience.

---

## BUG-002: Add to cart and remove from cart functionality does not work consistently

**Bug ID:** BUG-002  
**Module:** Inventory / Shopping Cart  
**Severity:** High  
**Priority:** P1  
**Status:** Observed – Requires product-specific reproduction evidence

### Steps to Reproduce

1. Open https://www.saucedemo.com/.
2. Log in using `problem_user`.
3. Navigate to the inventory page.
4. Click Add to cart for different products.
5. Observe whether the selected products are added.
6. Open the shopping cart.
7. Attempt to remove products that were added.

### Expected Result

- Every available product should be added to the cart when its Add to cart button is clicked.
- Every added product should be removable using its Remove button.
- The cart contents and item count should update correctly.

### Actual Result

- Add to cart functionality does not work for some products.
- Some products cannot be removed from the cart after being added.
  ![Bug 2](./reports/Bug2.png)

### Impact

Customers cannot reliably add or remove products, affecting the core shopping experience.

---

## BUG-003: Last name field does not accept input during checkout

**Bug ID:** BUG-003  
**Module:** Checkout – Customer Information  
**Severity:** High  
**Priority:** P1  
**Status:** Observed – Requires final evidence attachment

### Steps to Reproduce

1. Open https://www.saucedemo.com/.
2. Log in using `problem_user`.
3. Add a product to the shopping cart.
4. Open the cart and click Checkout.
5. Enter a first name.
6. Attempt to enter a last name in the Last Name field.
7. Enter the postal code.
8. Click Continue.

### Expected Result

The customer should be able to enter all mandatory details:

- First name
- Last name
- Postal code

The application should validate the details and allow the customer to proceed to the next checkout step when the inputs are valid.

### Actual Result

The last name field does not accept input. Consequently, checkout validation fails and the customer cannot proceed to the next step.
![Bug 3](./reports/Bug3.png)

### Impact

Customers are blocked from completing checkout and placing an order.

---

## Overall Summary

| Bug ID  | Description                                | Severity |
| ------- | ------------------------------------------ | -------- |
| BUG-001 | Incorrect product images                   | Medium   |
| BUG-002 | Inconsistent add/remove cart functionality | High     |
| BUG-003 | Last name field does not accept input      | High     |
