from datetime import datetime
from pathlib import Path

from playwright.sync_api import Page, expect


def test_demoqa_webtables_css_selectors(page: Page):
    page.goto("https://demoqa.com/webtables")

    page.locator('button:has-text("Add")').click()
    page.wait_for_selector(
        "div.modal-content div.modal-header .modal-title:has-text('Registration Form')",
        state="visible",
    )

    assert page.is_visible(
        "div.modal-content div.modal-header .modal-title:has-text('Registration Form')"
    )

    page.fill('input[placeholder="First Name"]', "Ivan")
    page.fill("#lastName", "Ivanov")
    page.fill("#userEmail", "ivanov@example.com")
    page.fill("#age", "30")
    page.fill("#salary", "100000")
    page.fill("#department", "QA")
    page.click("#submit")


def test_demoqa_automation_practice_form(page: Page):
    page.goto("https://demoqa.com/automation-practice-form")

    date_of_birth_value = page.get_attribute("#dateOfBirthInput", "value")
    assert date_of_birth_value is not None
    assert datetime.strptime(date_of_birth_value, "%d %b %Y").date() == datetime.now().date()

    page.fill("#firstName", "Ivan")
    page.type("#lastName", "Petrov")
    page.fill("#userEmail", "ivan.petrov@example.com")
    page.locator('label[for="gender-radio-1"]').click()
    page.fill("#userNumber", "9991234567")
    page.fill("#subjectsInput", "Maths")
    page.locator("#subjectsInput").press("Enter")
    page.locator('label[for="hobbies-checkbox-1"]').click()
    upload_file_path = (
        Path(__file__).resolve().parents[1]
        / "tests"
        / "resources"
        / "uploads"
        / "Screenshot_3.png"
    )
    page.set_input_files("#uploadPicture", str(upload_file_path))
    page.type("#currentAddress", "Moscow, Mashkova 1")
    page.click("#state")
    page.locator("#react-select-3-option-0").click()
    page.click("#city")
    page.locator("#react-select-4-option-0").click()

    footer_text = page.text_content("footer")
    expected_footer_text = (
        f"© 2013-{datetime.now().year} TOOLSQA.COM | ALL RIGHTS RESERVED."
    )
    assert footer_text == expected_footer_text

    page.locator("#submit").scroll_into_view_if_needed()
    page.click("#submit")

    expect(page.locator(".modal-content")).to_be_visible()


def test_demoqa_radio_button_states(page: Page):
    page.goto("https://demoqa.com/radio-button")

    assert page.is_enabled("#yesRadio")
    assert page.is_enabled("#impressiveRadio")
    assert not page.is_enabled("#noRadio")


def test_demoqa_checkbox_visibility(page: Page):
    page.goto("https://demoqa.com/checkbox")

    assert page.is_visible('span:text-is("Home")')
    assert not page.is_visible('span:text-is("Desktop")')

    page.locator("span.rc-tree-switcher").first.click()

    assert page.is_visible('span:text-is("Desktop")')


def test_demoqa_dynamic_properties_wait(page: Page):
    page.goto("https://demoqa.com/dynamic-properties")

    assert page.is_hidden("#visibleAfter")
    page.wait_for_selector("#visibleAfter", state="visible", timeout=10000)
