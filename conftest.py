import pytest
from playwright.sync_api import Page
from config.settings import HEADLESS, SLOW_MO


@pytest.fixture(scope="session")
def browser_type_launch_args() -> dict:
    return {
        "headless": HEADLESS,
        "slow_mo": SLOW_MO,
    }

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args) -> dict:
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "locale": "ru-RU",
        "ignore_https_errors": True,
    }

# --- Base page fixture ---

@pytest.fixture
def app_page(page: Page) -> Page:
    """Barcha testlar uchun asosiy sozlamalarga ega tayyor sahifa."""
    page.set_default_timeout(10_000)
    page.set_default_navigation_timeout(15_000)
    return page