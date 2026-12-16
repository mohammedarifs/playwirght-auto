"""Pytest configuration and global fixtures.

This module contains pytest configuration, hooks, and global fixtures
that are available to all test modules.
"""

import os
import sys
from pathlib import Path
from typing import Generator, Any
import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright
from utils.logger import get_logger
from utils.browser_manager import BrowserManager
from config.config import Config

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

logger = get_logger(__name__)


def pytest_configure(config: pytest.Config) -> None:
    """Pytest configuration hook.
    
    Args:
        config: Pytest configuration object
    """
    # Create necessary directories
    directories = [
        'reports/html',
        'reports/json',
        'reports/allure-results',
        'reports/screenshots',
        'logs'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    
    logger.info("Pytest configuration completed")


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add custom command line options.
    
    Args:
        parser: Pytest parser object
    """
    parser.addoption(
        "--browser",
        action="store",
        default="chromium",
        help="Browser to run tests: chromium, firefox, webkit"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode"
    )
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="Environment to run tests: dev, staging, prod"
    )
    parser.addoption(
        "--slowmo",
        action="store",
        default=0,
        type=int,
        help="Slow down operations by specified milliseconds"
    )


@pytest.fixture(scope="session")
def config(request: pytest.FixtureRequest) -> Config:
    """Provide configuration object.
    
    Args:
        request: Pytest fixture request
        
    Returns:
        Config: Configuration object
    """
    env = request.config.getoption("--env")
    config_obj = Config(environment=env)
    logger.info(f"Loaded configuration for environment: {env}")
    return config_obj


@pytest.fixture(scope="session")
def browser_type_name(request: pytest.FixtureRequest) -> str:
    """Get browser type from command line.
    
    Args:
        request: Pytest fixture request
        
    Returns:
        str: Browser type name
    """
    return request.config.getoption("--browser")


@pytest.fixture(scope="session")
def headless(request: pytest.FixtureRequest) -> bool:
    """Get headless mode from command line.
    
    Args:
        request: Pytest fixture request
        
    Returns:
        bool: Headless mode flag
    """
    return request.config.getoption("--headless")


@pytest.fixture(scope="session")
def slow_mo(request: pytest.FixtureRequest) -> int:
    """Get slow motion value from command line.
    
    Args:
        request: Pytest fixture request
        
    Returns:
        int: Slow motion milliseconds
    """
    return request.config.getoption("--slowmo")


@pytest.fixture(scope="session")
def playwright_instance() -> Generator[Playwright, None, None]:
    """Provide Playwright instance.
    
    Yields:
        Playwright: Playwright instance
    """
    from playwright.sync_api import sync_playwright
    
    with sync_playwright() as playwright:
        logger.info("Playwright instance created")
        yield playwright
        logger.info("Playwright instance closed")


@pytest.fixture(scope="session")
def browser(
    playwright_instance: Playwright,
    browser_type_name: str,
    headless: bool,
    slow_mo: int
) -> Generator[Browser, None, None]:
    """Provide browser instance.
    
    Args:
        playwright_instance: Playwright instance
        browser_type_name: Browser type name
        headless: Headless mode flag
        slow_mo: Slow motion milliseconds
        
    Yields:
        Browser: Browser instance
    """
    browser_manager = BrowserManager(playwright_instance)
    browser_instance = browser_manager.launch_browser(
        browser_type=browser_type_name,
        headless=headless,
        slow_mo=slow_mo
    )
    logger.info(f"Browser launched: {browser_type_name}")
    yield browser_instance
    browser_instance.close()
    logger.info("Browser closed")


@pytest.fixture(scope="function")
def context(browser: Browser, config: Config) -> Generator[BrowserContext, None, None]:
    """Provide browser context.
    
    Args:
        browser: Browser instance
        config: Configuration object
        
    Yields:
        BrowserContext: Browser context
    """
    context = browser.new_context(
        viewport={
            'width': config.viewport_width,
            'height': config.viewport_height
        },
        locale='en-US',
        timezone_id='America/New_York',
        permissions=[],
        ignore_https_errors=True
    )
    logger.info("Browser context created")
    yield context
    context.close()
    logger.info("Browser context closed")


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Generator[Page, None, None]:
    """Provide page instance.
    
    Args:
        context: Browser context
        
    Yields:
        Page: Page instance
    """
    page = context.new_page()
    logger.info("New page created")
    yield page
    page.close()
    logger.info("Page closed")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo) -> Generator[None, Any, None]:
    """Hook to capture test results and take screenshots on failure.
    
    Args:
        item: Test item
        call: Call information
    """
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        # Get page fixture if available
        if "page" in item.funcargs:
            page = item.funcargs["page"]
            screenshot_dir = Path("reports/screenshots")
            screenshot_dir.mkdir(parents=True, exist_ok=True)
            
            screenshot_path = screenshot_dir / f"{item.name}_{report.when}.png"
            page.screenshot(path=str(screenshot_path))
            logger.error(f"Test failed: {item.name}. Screenshot saved: {screenshot_path}")


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    """Modify test collection.
    
    Args:
        config: Pytest configuration
        items: List of collected test items
    """
    logger.info(f"Collected {len(items)} test items")


def pytest_sessionstart(session: pytest.Session) -> None:
    """Called after Session object creation.
    
    Args:
        session: Pytest session
    """
    logger.info("="*80)
    logger.info("Test session started")
    logger.info("="*80)


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    """Called after whole test run.
    
    Args:
        session: Pytest session
        exitstatus: Exit status code
    """
    logger.info("="*80)
    logger.info(f"Test session finished with exit status: {exitstatus}")
    logger.info("="*80)