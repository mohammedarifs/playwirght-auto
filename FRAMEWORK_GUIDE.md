# Playwright Python BDD Framework - Complete Guide

## 📚 Table of Contents

1. [Framework Overview](#framework-overview)
2. [Architecture](#architecture)
3. [Folder Structure](#folder-structure)
4. [Setup Instructions](#setup-instructions)
5. [Writing Tests](#writing-tests)
6. [Running Tests](#running-tests)
7. [Configuration](#configuration)
8. [Reporting](#reporting)
9. [CI/CD Integration](#cicd-integration)
10. [Best Practices](#best-practices)
11. [Troubleshooting](#troubleshooting)

---

## Framework Overview

This is an enterprise-grade test automation framework built with:

- **Playwright** - Modern browser automation
- **Python** - Programming language
- **Behave** - BDD framework using Gherkin
- **Pytest** - Unit and integration testing
- **Page Object Model** - Design pattern for maintainability
- **Allure** - Advanced reporting

### Key Features

✅ **BDD Support** - Write tests in Gherkin for better collaboration  
✅ **Multi-Browser** - Chrome, Firefox, Safari, Edge support  
✅ **Multi-Environment** - Dev, Staging, Production configurations  
✅ **API Testing** - Built-in REST API testing capabilities  
✅ **Parallel Execution** - Run tests faster with parallel workers  
✅ **Rich Reporting** - HTML, JSON, and Allure reports  
✅ **CI/CD Ready** - GitHub Actions workflow included  
✅ **Type Hints** - Full type annotations for better IDE support  
✅ **Logging** - Comprehensive logging for debugging  
✅ **Screenshots** - Automatic screenshot on failure  

---

## Architecture

### Layered Architecture

```
┌──────────────────────────────────────────────────────────┐
│                    Test Layer                              │
│  Features (Gherkin) → Step Definitions → Page Objects    │
└──────────────────────────────────────────────────────────┘
                           ↓
┌──────────────────────────────────────────────────────────┐
│                 Page Object Layer                        │
│  Base Page → Page Objects → Components → Locators     │
└──────────────────────────────────────────────────────────┘
                           ↓
┌──────────────────────────────────────────────────────────┐
│                  Utilities Layer                         │
│  Browser Manager | API Client | Helpers | Logger         │
└──────────────────────────────────────────────────────────┘
                           ↓
┌──────────────────────────────────────────────────────────┐
│                Configuration Layer                       │
│  Environment Configs | Settings | Secrets                │
└──────────────────────────────────────────────────────────┘
```

### Design Patterns

1. **Page Object Model (POM)** - Encapsulate page elements and actions
2. **Factory Pattern** - Browser and configuration management
3. **Singleton Pattern** - Logger and configuration instances
4. **Builder Pattern** - Test data generation
5. **Strategy Pattern** - Different execution strategies

---

## Folder Structure

```
playwright-python-bdd-framework/
├── .github/workflows/          # CI/CD pipelines
├── config/                     # Configuration management
│   ├── environments/          # Environment-specific configs
│   └── config.py              # Configuration class
├── features/                   # BDD feature files
│   ├── ui/                    # UI test scenarios
│   ├── api/                   # API test scenarios
│   └── environment.py         # Behave hooks
├── step_definitions/          # Step implementations
│   ├── ui/                    # UI step definitions
│   └── api/                   # API step definitions
├── pages/                      # Page objects
│   ├── components/            # Reusable components
│   ├── base_page.py           # Base page class
│   └── *_page.py              # Individual page objects
├── locators/                   # Element locators
├── utils/                      # Utility modules
│   ├── browser_manager.py     # Browser management
│   ├── api_client.py          # API client
│   ├── logger.py              # Logging utility
│   └── helpers.py             # Helper functions
├── fixtures/                   # Pytest fixtures
├── tests/                      # Pytest tests
│   ├── unit/                  # Unit tests
│   └── integration/           # Integration tests
├── test_data/                  # Test data files
├── reports/                    # Test reports
├── logs/                       # Execution logs
├── pytest.ini                  # Pytest configuration
├── behave.ini                  # Behave configuration
├── conftest.py                 # Pytest global fixtures
├── run_tests.py                # Test runner
└── requirements.txt            # Dependencies
```

---

## Setup Instructions

### 1. Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Git

### 2. Installation Steps

```bash
# Clone repository
git clone <repository-url>
cd playwright-python-bdd-framework

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install

# Setup environment variables
cp .env.example .env
# Edit .env with your configuration
```

### 3. Verify Installation

```bash
# Run smoke tests
python run_tests.py --type behave --tags @smoke --browser chromium
```

---

## Writing Tests

### BDD Feature Files

**Location:** `features/ui/` or `features/api/`

```gherkin
@ui @smoke
Feature: User Login
  As a user
  I want to login to the application
  So that I can access my dashboard

  Background:
    Given I am on the login page

  @positive @critical
  Scenario: Successful login
    When I enter username "user@example.com"
    And I enter password "SecurePass123!"
    And I click the login button
    Then I should be redirected to the dashboard
```

### Step Definitions

**Location:** `step_definitions/ui/` or `step_definitions/api/`

```python
from behave import given, when, then
from pages.login_page import LoginPage

@given('I am on the login page')
def step_navigate_to_login(context):
    context.login_page = LoginPage(context.page, context.config_obj)
    context.login_page.navigate_to_login()

@when('I enter username "{username}"')
def step_enter_username(context, username):
    context.login_page.enter_username(username)
```

### Page Objects

**Location:** `pages/`

```python
from pages.base_page import BasePage
from locators.login_locators import LoginLocators

class LoginPage(BasePage):
    def __init__(self, page, config=None):
        super().__init__(page, config)
        self.locators = LoginLocators()

    def enter_username(self, username: str) -> None:
        self.fill(self.locators.USERNAME_INPUT, username)

    def login(self, username: str, password: str) -> None:
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
```

### Locators

**Location:** `locators/`

```python
class LoginLocators:
    USERNAME_INPUT = "[data-testid='username-input']"
    PASSWORD_INPUT = "[data-testid='password-input']"
    LOGIN_BUTTON = "[data-testid='login-button']"
    ERROR_MESSAGE = "[data-testid='error-message']"
```

---

## Running Tests

### Behave (BDD) Tests

```bash
# Run all tests
python run_tests.py --type behave

# Run specific feature
behave features/ui/login.feature

# Run with tags
python run_tests.py --type behave --tags @smoke
python run_tests.py --type behave --tags "@ui and @critical"

# Run with specific browser
python run_tests.py --type behave --browser firefox

# Run in headless mode
python run_tests.py --type behave --headless

# Run in parallel
python run_tests.py --type behave --parallel 4

# Run for specific environment
python run_tests.py --type behave --env staging
```

### Pytest Tests

```bash
# Run all pytest tests
python run_tests.py --type pytest

# Run with markers
pytest -m smoke
pytest -m "api and critical"

# Run specific test file
pytest tests/unit/test_utils.py

# Run with coverage
pytest --cov=pages --cov=utils --cov-report=html

# Run in parallel
pytest -n auto
```

### Combined Execution

```bash
# Run both Behave and Pytest
python run_tests.py --type all --env dev --browser chromium
```

---

## Configuration

### Environment Configuration

**File:** `config/environments/{env}.json`

```json
{
  "base_url": "https://dev.example.com",
  "api_base_url": "https://api-dev.example.com",
  "browser": "chromium",
  "headless": false,
  "timeout": 30000,
  "viewport": {
    "width": 1920,
    "height": 1080
  }
}
```

### Environment Variables

**File:** `.env`

```env
ENVIRONMENT=dev
BASE_URL=https://dev.example.com
BROWSER=chromium
HEADLESS=false
LOG_LEVEL=INFO
TEST_USERNAME=testuser@example.com
TEST_PASSWORD=SecurePass123!
```

---

## Reporting

### HTML Reports

```bash
# Behave HTML report
behave -f html -o reports/html/report.html

# Pytest HTML report
pytest --html=reports/html/pytest_report.html
```

### Allure Reports

```bash
# Generate Allure results
behave -f allure_behave.formatter:AllureFormatter -o reports/allure-results

# Serve Allure report
allure serve reports/allure-results

# Generate static report
allure generate reports/allure-results -o reports/allure-report --clean
```

### JSON Reports

```bash
# Behave JSON report
behave -f json -o reports/json/report.json
```

---

## CI/CD Integration

### GitHub Actions

The framework includes a comprehensive CI/CD workflow:

**Features:**
- ✅ Multi-OS testing (Ubuntu, Windows, macOS)
- ✅ Multi-browser testing (Chrome, Firefox, Safari)
- ✅ Multi-Python version (3.9, 3.10, 3.11)
- ✅ Parallel execution
- ✅ Artifact uploads (reports, screenshots, logs)
- ✅ Allure report generation and deployment
- ✅ Manual workflow dispatch

**Workflow File:** `.github/workflows/ci-cd.yml`

### Manual Trigger

1. Go to **Actions** tab in GitHub
2. Select **Playwright BDD Tests**
3. Click **Run workflow**
4. Select environment, browser, and test type
5. Click **Run workflow**

---

## Best Practices

### 1. Test Organization

- ✅ Use meaningful scenario names
- ✅ Group related scenarios in features
- ✅ Use tags for categorization (@smoke, @regression, @critical)
- ✅ Keep scenarios independent

### 2. Page Objects

- ✅ One page object per page
- ✅ Keep locators separate
- ✅ Use descriptive method names
- ✅ Return page objects for method chaining

### 3. Locators

- ✅ Prefer data-testid attributes
- ✅ Use CSS selectors over XPath when possible
- ✅ Keep locators maintainable
- ✅ Avoid brittle selectors

### 4. Test Data

- ✅ Use data generators for dynamic data
- ✅ Store static data in JSON files
- ✅ Never hardcode credentials
- ✅ Use environment variables for sensitive data

### 5. Error Handling

- ✅ Use explicit waits
- ✅ Add meaningful assertions
- ✅ Log important actions
- ✅ Take screenshots on failure

### 6. Code Quality

- ✅ Follow PEP 8 style guide
- ✅ Use type hints
- ✅ Write docstrings
- ✅ Keep functions small and focused
- ✅ Use meaningful variable names

---

## Troubleshooting

### Common Issues

#### 1. Playwright Installation Issues

```bash
# Reinstall Playwright
pip uninstall playwright
pip install playwright
playwright install

# Install with dependencies
playwright install --with-deps
```

#### 2. Browser Launch Failures

```bash
# Check browser installation
playwright install chromium --force

# Run in headed mode for debugging
python run_tests.py --type behave --headless false
```

#### 3. Element Not Found

- Check locator accuracy
- Add explicit waits
- Verify page load state
- Check for dynamic content

#### 4. Timeout Issues

- Increase timeout in config
- Check network conditions
- Verify application performance
- Use appropriate wait strategies

#### 5. Import Errors

```bash
# Verify virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Debug Mode

```bash
# Run with verbose logging
python run_tests.py --type behave --env dev --browser chromium

# Check logs
tail -f logs/test_execution.log

# Run single scenario
behave features/ui/login.feature:10  # Line number
```

### Getting Help

- Check logs in `logs/test_execution.log`
- Review screenshots in `reports/screenshots/`
- Check Allure report for detailed information
- Review GitHub Actions logs for CI/CD issues

---

## Additional Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Behave Documentation](https://behave.readthedocs.io/)
- [Pytest Documentation](https://pytest.org/)
- [Allure Documentation](https://docs.qameta.io/allure/)

---

**Happy Testing! 🎉**