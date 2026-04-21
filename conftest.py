import os

import pytest

from common.tools import Tools

DEFAULT_UI_TIMEOUT = 30000


@pytest.fixture(scope="session")
def browser(playwright):
    browser_instance = playwright.chromium.launch(headless=os.getenv("PWDEBUG") != "1")
    yield browser_instance
    browser_instance.close()


@pytest.fixture(scope="function")
def context(browser):
    context_instance = browser.new_context()
    context_instance.tracing.start(screenshots=True, snapshots=True, sources=True)
    context_instance.set_default_timeout(DEFAULT_UI_TIMEOUT)
    yield context_instance
    log_name = f"trace_{Tools.get_timestamp()}.zip"
    trace_path = Tools.files_dir("playwright_trace", log_name)
    context_instance.tracing.stop(path=trace_path)
    context_instance.close()


@pytest.fixture(scope="function")
def page(context):
    page_instance = context.new_page()
    yield page_instance
    page_instance.close()
