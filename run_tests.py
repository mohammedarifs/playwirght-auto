#!/usr/bin/env python
"""Test runner script for executing Behave and Pytest tests.

This script provides a unified interface to run both BDD (Behave) and
unit/integration (Pytest) tests with various configuration options.
"""

import argparse
import sys
import subprocess
from pathlib import Path
from typing import List, Optional
import os
from utils.logger import get_logger

logger = get_logger(__name__)


class TestRunner:
    """Test runner for executing automation tests."""

    def __init__(self) -> None:
        """Initialize test runner."""
        self.project_root = Path(__file__).parent
        os.chdir(self.project_root)

    def run_behave_tests(
        self,
        tags: Optional[str] = None,
        feature: Optional[str] = None,
        parallel: int = 1,
        env: str = "dev",
        browser: str = "chromium",
        headless: bool = False,
        format_type: str = "pretty"
    ) -> int:
        """Run Behave BDD tests.

        Args:
            tags: Tag expression for filtering scenarios
            feature: Specific feature file to run
            parallel: Number of parallel processes
            env: Environment to run tests against
            browser: Browser type
            headless: Run in headless mode
            format_type: Output format type

        Returns:
            int: Exit code
        """
        logger.info("Starting Behave tests...")

        cmd: List[str] = ["behave"]

        # Add feature path or default
        if feature:
            cmd.append(feature)
        else:
            cmd.append("features")

        # Add tags
        if tags:
            cmd.extend(["--tags", tags])

        # Add format
        cmd.extend(["-f", format_type])

        # Add HTML report
        cmd.extend(["-f", "html", "-o", "reports/html/behave_report.html"])

        # Add JSON report
        cmd.extend(["-f", "json", "-o", "reports/json/behave_report.json"])

        # Add Allure report
        cmd.extend([
            "-f", "allure_behave.formatter:AllureFormatter",
            "-o", "reports/allure-results"
        ])

        # Add user data
        cmd.extend([
            "-D", f"env={env}",
            "-D", f"browser={browser}",
            "-D", f"headless={headless}"
        ])

        # Parallel execution
        if parallel > 1:
            cmd.extend(["--processes", str(parallel), "--parallel-element", "scenario"])

        logger.info(f"Executing command: {' '.join(cmd)}")

        try:
            result = subprocess.run(cmd, check=False)
            return result.returncode
        except Exception as e:
            logger.error(f"Error running Behave tests: {e}")
            return 1

    def run_pytest_tests(
        self,
        markers: Optional[str] = None,
        test_path: Optional[str] = None,
        parallel: int = 1,
        env: str = "dev",
        browser: str = "chromium",
        headless: bool = False
    ) -> int:
        """Run Pytest tests.

        Args:
            markers: Marker expression for filtering tests
            test_path: Specific test file or directory
            parallel: Number of parallel workers
            env: Environment to run tests against
            browser: Browser type
            headless: Run in headless mode

        Returns:
            int: Exit code
        """
        logger.info("Starting Pytest tests...")

        cmd: List[str] = ["pytest"]

        # Add test path or default
        if test_path:
            cmd.append(test_path)
        else:
            cmd.append("tests")

        # Add markers
        if markers:
            cmd.extend(["-m", markers])

        # Add custom options
        cmd.extend([
            f"--env={env}",
            f"--browser={browser}"
        ])

        if headless:
            cmd.append("--headless")

        # Parallel execution
        if parallel > 1:
            cmd.extend(["-n", str(parallel)])

        logger.info(f"Executing command: {' '.join(cmd)}")

        try:
            result = subprocess.run(cmd, check=False)
            return result.returncode
        except Exception as e:
            logger.error(f"Error running Pytest tests: {e}")
            return 1

    def generate_allure_report(self) -> None:
        """Generate and serve Allure report."""
        logger.info("Generating Allure report...")

        try:
            # Generate report
            subprocess.run(
                ["allure", "generate", "reports/allure-results", "-o", "reports/allure-report", "--clean"],
                check=True
            )
            logger.info("Allure report generated successfully")

            # Serve report
            logger.info("Starting Allure server...")
            subprocess.run(["allure", "serve", "reports/allure-results"], check=False)
        except FileNotFoundError:
            logger.warning("Allure command not found. Please install Allure CLI.")
        except Exception as e:
            logger.error(f"Error generating Allure report: {e}")


def main() -> int:
    """Main entry point for test runner.

    Returns:
        int: Exit code
    """
    parser = argparse.ArgumentParser(
        description="Test runner for Playwright Python BDD Framework",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        "--type",
        choices=["behave", "pytest", "all"],
        default="behave",
        help="Type of tests to run (default: behave)"
    )

    parser.add_argument(
        "--tags",
        type=str,
        help="Behave tags to filter scenarios (e.g., '@smoke and not @wip')"
    )

    parser.add_argument(
        "--markers",
        type=str,
        help="Pytest markers to filter tests (e.g., 'smoke and not wip')"
    )

    parser.add_argument(
        "--feature",
        type=str,
        help="Specific feature file to run (Behave only)"
    )

    parser.add_argument(
        "--test-path",
        type=str,
        help="Specific test file or directory (Pytest only)"
    )

    parser.add_argument(
        "--env",
        type=str,
        default="dev",
        choices=["dev", "staging", "prod"],
        help="Environment to run tests against (default: dev)"
    )

    parser.add_argument(
        "--browser",
        type=str,
        default="chromium",
        choices=["chromium", "firefox", "webkit"],
        help="Browser to use (default: chromium)"
    )

    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser in headless mode"
    )

    parser.add_argument(
        "--parallel",
        type=int,
        default=1,
        help="Number of parallel workers (default: 1)"
    )

    parser.add_argument(
        "--format",
        type=str,
        default="pretty",
        choices=["pretty", "plain", "json", "progress"],
        help="Behave output format (default: pretty)"
    )

    parser.add_argument(
        "--allure",
        action="store_true",
        help="Generate and serve Allure report after test execution"
    )

    args = parser.parse_args()

    runner = TestRunner()
    exit_code = 0

    try:
        if args.type in ["behave", "all"]:
            exit_code = runner.run_behave_tests(
                tags=args.tags,
                feature=args.feature,
                parallel=args.parallel,
                env=args.env,
                browser=args.browser,
                headless=args.headless,
                format_type=args.format
            )

        if args.type in ["pytest", "all"]:
            pytest_exit_code = runner.run_pytest_tests(
                markers=args.markers,
                test_path=args.test_path,
                parallel=args.parallel,
                env=args.env,
                browser=args.browser,
                headless=args.headless
            )
            exit_code = exit_code or pytest_exit_code

        if args.allure:
            runner.generate_allure_report()

        if exit_code == 0:
            logger.info("✅ All tests passed successfully!")
        else:
            logger.error("❌ Some tests failed. Check reports for details.")

        return exit_code

    except KeyboardInterrupt:
        logger.warning("Test execution interrupted by user")
        return 130
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())