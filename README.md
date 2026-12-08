# QA Engineer Assignment – UI & API Automation Framework

## 1. Project Overview

This project implements automated UI and API testing as part of a QA Engineer technical assessment.

The project covers an end-to-end shopping journey using Sauce Demo and REST API testing using Restful-Booker.

**Applications Under Test:**

- UI: https://www.saucedemo.com/
- API: https://restful-booker.herokuapp.com/

## 2. Technology Stack

| Technology        | Purpose                             |
| ----------------- | ----------------------------------- |
| Python            | Programming language                |
| Playwright        | Browser automation                  |
| Pytest            | Test execution and test framework   |
| Requests          | API automation                      |
| Page Object Model | UI framework design pattern         |
| Git & GitHub      | Version control and code repository |

## 3. Project Structure

```text
QA_Engineer_Assignment/
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── ui/
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   ├── test_cart.py
│   │   ├── test_checkout.py
│   │   └── test_logout.py
│   │
│   └── api/
│       ├── conftest.py
│       └── test_booking_api.py
│
├── TEST_PLAN.md
├── BUG_REPORTS.md
├── AI_USAGE_NOTES.md
├── README.md
├── requirements.txt
├── pytest.ini
└── .gitignore
```

## 4. Installation and Setup

### Prerequisites

- Python 3.13.7
- VS Code or another Python IDE
- Git
- Internet connection

### Step 1: Clone the repository

```bash
git clone <https://github.com/Akhith007/QA_Engineer_Assignment_StackGuard.git>
cd QA_Engineer_Assignment
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Install Playwright browser

```bash
python -m playwright install chromium
```

## 5. Execute Tests

### Run all UI tests

```bash
python -m pytest tests/ui -v
```

### Run all API tests

```bash
python -m pytest tests/api -v
```

### Run the complete test suite

```bash
python -m pytest tests -v
```

### Run a specific test file

```bash
python -m pytest tests/ui/test_login.py -v
```

## 6. Test Coverage

### UI Automation – Sauce Demo

The UI automation covers:

- Valid and invalid login scenarios
- Locked-out user validation
- Product listing verification
- Product sorting
- Adding products to cart
- Cart item verification
- Removing products
- Checkout form validation
- Successful checkout
- Order confirmation
- Checkout cancellation
- Logout and protected-page access

### API Automation – Restful-Booker

The API automation covers:

- Create booking – POST
- Read booking – GET
- Update booking – PUT
- Partial update – PATCH
- Delete booking – DELETE
- Read nonexistent booking
- Update without authentication token
- Delete without authentication token
- Invalid authentication credentials
- Retrieve booking IDs

## 7. Execution Results

Initial combined execution:

| Test Category  | Passed | Failed |
| -------------- | -----: | -----: |
| UI Automation  |     23 |      0 |
| API Automation |     10 |      0 |
| Total          |     33 |      0 |

**Result:** 33 automated tests passed in the recorded combined execution.

## 8. Framework Design

### Page Object Model (POM)

The UI framework follows the Page Object Model.

Each application page has a separate Python class containing its locators and reusable actions.

Benefits:

- Improved code reusability
- Easier maintenance
- Separation of test logic and page interactions
- Better readability

### Pytest Fixtures

Fixtures are used for reusable test setup and teardown.

Examples:

- Browser page fixture
- Login page fixture
- Inventory page fixture
- API authentication token fixture
- Booking creation and cleanup fixture

### Assertions

Playwright assertions and Python assertions are used to validate application behavior and API responses.

Tests verify expected outcomes rather than simply performing clicks.

## 9. Defect Reports

Exploratory testing was performed using the Sauce Demo `problem_user` account.

Three issues were observed:

1. Product inventory cards display incorrect, repeated dog images.
2. Add-to-cart and remove-from-cart operations do not work consistently.
3. Last name field does not accept input during checkout.

Detailed reproduction steps and impact are documented in `BUG_REPORTS.md`.

## 10. AI Usage

ChatGPT was used as an assistant for test planning, framework development, test-case suggestions and debugging.

All generated code was executed and validated. Incorrect initial test expectations were corrected after observing actual application behavior.

Detailed information is available in `AI_USAGE_NOTES.md`.

## 11. Author

**QA Engineer Assignment Submission**

Framework developed using Python, Playwright, Pytest and Requests.
