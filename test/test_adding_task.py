import re
from playwright.sync_api import Page


def test_example(page: Page) -> None:
    page.goto("http://localhost:5000/")
    page.get_by_role("textbox", name="Task name").click()
    page.get_by_role("textbox", name="Task name").fill("Buy Shirt")
    page.locator("select[name=\"priority\"]").select_option("low")
    page.locator("select[name=\"category\"]").select_option("SHOPPING")
    page.get_by_role("button", name="Add Task").click()
