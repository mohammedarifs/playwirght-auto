# Playwright Python BDD Test Automation Framework

## 🏗️ Framework Architecture

This is a comprehensive, enterprise-grade test automation framework built using **Playwright**, **Python**, **Behave (BDD)**, and **Pytest**. It supports both **UI and API testing** with a scalable folder structure suitable for medium to large projects.

### Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     CI/CD Pipeline (GitHub Actions)              │
│  - Automated test execution on PR/Push                          │
│  - Parallel execution with matrix strategy                       │
│  - HTML & Allure report generation                              │
└─────────────────────────────────────────────────────────────────┘
                              |
                              v
┌─────────────────────────────────────────────────────────────────┐
│                    Test Execution Layer                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Behave     │  │    Pytest    │  │   Runner     │          │
│  │   (BDD)      │  │   (Unit)     │  │   Scripts    │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              |
                              v
┌─────────────────────────────────────────────────────────────────┐
│                    Test Definition Layer                         │
│  ┌──────────────────────────────────────────────────┐           │
│  │  Features (Gherkin)  │  Step Definitions         │           │
│  │  - UI Tests          │  - Page Object Methods    │           │
│  │  - API Tests         │  - API Client Methods     │           │
│  └──────────────────────────────────────────────────┘           │
└─────────────────────────────────────────────────────────────────┘
                              |
                              v
┌─────────────────────────────────────────────────────────────────┐
│                    Page Object Model (POM)                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Pages      │  │   Locators   │  │  Components  │          │
│  │   (Actions)  │  │   (Selectors)│  │  (Reusable)  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              |
                              v
┌─────────────────────────────────────────────────────────────────┐
│                    Core Utilities Layer                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Browser    │  │   API Client │  │   Logger     │          │
│  │   Manager    │  │   (Requests) │  │   (Logging)  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Config     │  │   Helpers    │  │   Fixtures   │          │
│  │   Manager    │  │   (Utils)    │  │   (Pytest)   │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              |
                              v
┌─────────────────────────────────────────────────────────────────┐
│                    Reporting & Logging                           │
│  - HTML Reports (Behave)                                         │
│  - Allure Reports                                                │
│  - JSON Reports                                                  │
│  - Structured Logging (File + Console)                           │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 Folder Structure

```
playwright-python-bdd-framework/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml                    # GitHub Actions CI/CD pipeline
│
├── config/
│   ├── __init__.py
│   ├── config.py                        # Configuration management
│   └── environments/
│       ├── dev.json                     # Dev environment config
│       ├── staging.json                 # Staging environment config
│       └── prod.json                    # Production environment config
│
├── features/
│   ├── ui/
│   │   ├── login.feature                # UI test scenarios (Gherkin)
│   │   └── dashboard.feature
│   ├── api/
│   │   ├── user_api.feature             # API test scenarios (Gherkin)
│   │   └── product_api.feature
│   └── environment.py                   # Behave environment hooks
│
├── step_definitions/
│   ├── __init__.py
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── login_steps.py               # Step definitions for UI tests
│   │   └── dashboard_steps.py
│   └── api/
│       ├── __init__.py
│       ├── user_api_steps.py            # Step definitions for API tests
│       └── product_api_steps.py
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py                     # Base page class with common methods
│   ├── login_page.py                    # Login page object
│   ├── dashboard_page.py                # Dashboard page object
│   └── components/
│       ├── __init__.py
│       ├── header_component.py          # Reusable header component
│       └── sidebar_component.py         # Reusable sidebar component
│
├── locators/
│   ├── __init__.py
│   ├── login_locators.py                # Locators for login page
│   ├── dashboard_locators.py            # Locators for dashboard page
│   └── common_locators.py               # Common locators across pages
│
├── utils/
│   ├── __init__.py
│   ├── browser_manager.py               # Browser initialization & management
│   ├── api_client.py                    # API client for REST API testing
│   ├── logger.py                        # Logging utility
│   ├── helpers.py                       # Helper functions (screenshots, waits, etc.)
│   ├── data_generator.py                # Test data generation utilities
│   └── file_handler.py                  # File read/write operations
│
├── fixtures/
│   ├── __init__.py
│   └── pytest_fixtures.py               # Pytest fixtures for setup/teardown
│
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── __init__.py
│   │   └── test_utils.py                # Unit tests for utilities
│   └── integration/
│       ├── __init__.py
│       └── test_api_integration.py      # Integration tests
│
├── reports/
│   ├── html/                            # HTML reports
│   ├── json/                            # JSON reports
│   ├── allure-results/                  # Allure results
│   └── screenshots/                     # Test failure screenshots
│
├── logs/
│   └── test_execution.log               # Execution logs
│
├── test_data/
│   ├── ui/
│   │   └── login_data.json              # Test data for UI tests
│   └── api/
│       └── user_data.json               # Test data for API tests
│
├── .env.example                         # Environment variables template
├── .gitignore                           # Git ignore file
├── pytest.ini                           # Pytest configuration
├── behave.ini                           # Behave configuration
├── requirements.txt                     # Python dependencies
├── conftest.py                          # Pytest configuration and fixtures
├── run_tests.py                         # Test runner script
└── README.md                            # This file
```

---

## 🚀 Features

### Core Capabilities
- ✅ **BDD with Behave**: Write tests in Gherkin syntax for better collaboration
- ✅ **Playwright Integration**: Modern, fast, and reliable browser automation
- ✅ **Page Object Model (POM)**: Maintainable and scalable test structure
- ✅ **API Testing**: Built-in REST API testing with requests library
- ✅ **Pytest Support**: Unit and integration testing with pytest
- ✅ **Parallel Execution**: Run tests in parallel for faster execution
- ✅ **Multi-Browser Support**: Chrome, Firefox, Safari, Edge
- ✅ **Multi-Environment**: Dev, Staging, Production configurations
- ✅ **Logging**: Structured logging with file and console output
- ✅ **Reporting**: HTML, JSON, and Allure reports
- ✅ **Screenshots**: Automatic screenshot capture on test failure
- ✅ **CI/CD Ready**: GitHub Actions workflow included
- ✅ **Type Hints**: Full type annotation for better IDE support
- ✅ **Configuration Management**: Environment-based configuration

### Advanced Features
- 🔒 **Security**: No hardcoded credentials, environment variable support
- 📊 **Data-Driven Testing**: JSON-based test data management
- 🎯 **Custom Fixtures**: Reusable pytest fixtures
- 🛠️ **Helper Utilities**: Screenshot, wait, data generation utilities
- 📝 **Comprehensive Logging**: Detailed execution logs
- 🔄 **Retry Mechanism**: Automatic retry on flaky tests
- 🌐 **Cross-Platform**: Works on Windows, macOS, Linux

---

## 📋 Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Git

---

## 🔧 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd playwright-python-bdd-framework
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright Browsers

```bash
playwright install
```

### 5. Setup Environment Variables

```bash
cp .env.example .env
# Edit .env file with your configuration
```

---

## 🏃 Running Tests

### Run All BDD Tests (Behave)

```bash
python run_tests.py --type behave
```

### Run Specific Feature

```bash
behave features/ui/login.feature
```

### Run with Tags

```bash
behave --tags=@smoke
behave --tags=@regression
behave --tags="@ui and @critical"
```

### Run Pytest Tests

```bash
python run_tests.py --type pytest
```

### Run with Specific Browser

```bash
python run_tests.py --browser chrome
python run_tests.py --browser firefox
python run_tests.py --browser webkit
```

### Run in Headless Mode

```bash
python run_tests.py --headless
```

### Run in Parallel

```bash
python run_tests.py --parallel 4
```

### Run for Specific Environment

```bash
python run_tests.py --env staging
```

---

## 📊 Reporting

### HTML Report (Behave)

```bash
behave -f html -o reports/html/report.html
```

### Allure Report

```bash
# Generate Allure results
behave -f allure_behave.formatter:AllureFormatter -o reports/allure-results

# Serve Allure report
allure serve reports/allure-results
```

### JSON Report

```bash
behave -f json -o reports/json/report.json
```

---

## 🧪 Writing Tests

### Example Feature File (UI)

```gherkin
# features/ui/login.feature
@ui @smoke
Feature: User Login
  As a user
  I want to login to the application
  So that I can access my dashboard

  Background:
    Given I am on the login page

  @positive
  Scenario: Successful login with valid credentials
    When I enter username "testuser@example.com"
    And I enter password "SecurePass123!"
    And I click the login button
    Then I should be redirected to the dashboard
    And I should see welcome message "Welcome, Test User"

  @negative
  Scenario Outline: Failed login with invalid credentials
    When I enter username "<username>"
    And I enter password "<password>"
    And I click the login button
    Then I should see error message "<error>"

    Examples:
      | username              | password      | error                    |
      | invalid@example.com   | WrongPass123  | Invalid credentials      |
      | testuser@example.com  | wrong         | Invalid credentials      |
      |                       | SecurePass123!| Username is required     |
```

### Example Step Definition

```python
# step_definitions/ui/login_steps.py
from behave import given, when, then
from pages.login_page import LoginPage

@given('I am on the login page')
def step_navigate_to_login(context):
    context.login_page = LoginPage(context.page)
    context.login_page.navigate()

@when('I enter username "{username}"')
def step_enter_username(context, username):
    context.login_page.enter_username(username)

@when('I enter password "{password}"')
def step_enter_password(context, password):
    context.login_page.enter_password(password)

@when('I click the login button')
def step_click_login(context):
    context.login_page.click_login_button()

@then('I should be redirected to the dashboard')
def step_verify_dashboard(context):
    assert context.page.url.endswith('/dashboard'), "Not redirected to dashboard"
```

### Example Page Object

```python
# pages/login_page.py
from pages.base_page import BasePage
from locators.login_locators import LoginLocators
from typing import Optional

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.locators = LoginLocators()

    def navigate(self) -> None:
        """Navigate to login page."""
        self.page.goto(f"{self.config.base_url}/login")
        self.wait_for_page_load()

    def enter_username(self, username: str) -> None:
        """Enter username in the username field."""
        self.fill(self.locators.USERNAME_INPUT, username)

    def enter_password(self, password: str) -> None:
        """Enter password in the password field."""
        self.fill(self.locators.PASSWORD_INPUT, password)

    def click_login_button(self) -> None:
        """Click the login button."""
        self.click(self.locators.LOGIN_BUTTON)

    def get_error_message(self) -> Optional[str]:
        """Get error message text."""
        return self.get_text(self.locators.ERROR_MESSAGE)
```

---

## 🔧 Configuration

### Environment Configuration

Edit files in `config/environments/` to set environment-specific values:

```json
// config/environments/dev.json
{
  "base_url": "https://dev.example.com",
  "api_base_url": "https://api-dev.example.com",
  "timeout": 30000,
  "headless": false,
  "browser": "chromium",
  "viewport": {
    "width": 1920,
    "height": 1080
  }
}
```

### Pytest Configuration (pytest.ini)

```ini
[pytest]
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    -v
    --tb=short
    --strict-markers
    --disable-warnings
    --alluredir=reports/allure-results
markers =
    smoke: Smoke tests
    regression: Regression tests
    ui: UI tests
    api: API tests
    critical: Critical tests
```

### Behave Configuration (behave.ini)

```ini
[behave]
paths = features
show_skipped = false
show_timings = true
format = pretty
logging_level = INFO
junit = true
junit_directory = reports/junit
```

---

## 🔄 CI/CD Integration

The framework includes a GitHub Actions workflow (`.github/workflows/ci-cd.yml`) that:

- ✅ Runs on every push and pull request
- ✅ Executes tests in parallel across multiple browsers
- ✅ Generates and uploads test reports
- ✅ Supports manual workflow dispatch
- ✅ Configurable for different environments

### Manual Trigger

1. Go to Actions tab in GitHub
2. Select "Playwright BDD Tests"
3. Click "Run workflow"
4. Select environment and browser

---

## 📝 Logging

Logs are stored in `logs/test_execution.log` with the following format:

```
2026-07-06 16:46:23,456 - INFO - [LoginPage] Navigating to login page
2026-07-06 16:46:24,123 - INFO - [LoginPage] Entering username: testuser@example.com
2026-07-06 16:46:24,567 - INFO - [LoginPage] Clicking login button
2026-07-06 16:46:25,890 - INFO - [LoginPage] Login successful
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 📧 Support

For issues and questions, please create an issue in the repository.

---

## 🙏 Acknowledgments

- [Playwright](https://playwright.dev/)
- [Behave](https://behave.readthedocs.io/)
- [Pytest](https://pytest.org/)
- [Allure](https://docs.qameta.io/allure/)

---

**Happy Testing! 🎉**