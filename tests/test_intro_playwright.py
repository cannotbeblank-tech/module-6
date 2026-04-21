from datetime import datetime
from random import randint

from playwright.sync_api import Page, expect


def test_multiple_browsers(playwright):
    chromium_browser = playwright.chromium.launch(headless=True)
    firefox_browser = playwright.firefox.launch(headless=True)

    chromium_page = chromium_browser.new_page()
    firefox_page = firefox_browser.new_page()

    chromium_page.goto("https://demoqa.com/text-box")
    firefox_page.goto("https://www.google.com")

    expect(chromium_page).to_have_url("https://demoqa.com/text-box")
    expect(firefox_page).to_have_url("https://www.google.com/")

    chromium_browser.close()
    firefox_browser.close()


def test_chromium_with_two_contexts(browser):
    context_one = browser.new_context()
    context_two = browser.new_context()

    page_one_first = context_one.new_page()
    page_one_second = context_one.new_page()
    page_two_first = context_two.new_page()
    page_two_second = context_two.new_page()

    page_one_first.goto("https://demoqa.com/text-box")
    page_one_second.goto("https://demoqa.com/webtables")
    page_two_first.goto("https://www.wikipedia.org")
    page_two_second.goto("https://www.google.com")

    expect(page_one_first).to_have_url("https://demoqa.com/text-box")
    expect(page_one_second).to_have_url("https://demoqa.com/webtables")
    expect(page_two_first).to_have_url("https://www.wikipedia.org/")
    expect(page_two_second).to_have_url("https://www.google.com/")

    page_one_first.close()
    page_one_second.close()
    page_two_first.close()
    page_two_second.close()
    context_one.close()
    context_two.close()


def test_demoqa_text_box(page: Page):
    page.goto("https://demoqa.com/text-box")

    page.fill("#userName", "testQa")
    page.fill("#userEmail", "test@qa.com")
    page.fill("#currentAddress", "Phuket, Thalang 99")
    page.fill("#permanentAddress", "Moscow, Mashkova 1")
    page.click("button#submit")

    expect(page.locator("#output #name")).to_have_text("Name:testQa")
    expect(page.locator("#output #email")).to_have_text("Email:test@qa.com")
    expect(page.locator("#output #currentAddress")).to_have_text(
        "Current Address :Phuket, Thalang 99"
    )
    expect(page.locator("#output #permanentAddress")).to_have_text(
        "Permananet Address :Moscow, Mashkova 1"
    )


def test_cinescope_registration(page: Page):
    page.goto("https://dev-cinescope.coconutqa.ru/register")

    username_locator = '[data-qa-id="register_full_name_input"], input[name="fullName"]'
    email_locator = '[data-qa-id="register_email_input"], input[name="email"]'
    password_locator = '[data-qa-id="register_password_input"], input[name="password"]'
    repeat_password_locator = (
        '[data-qa-id="register_password_repeat_input"], input[name="passwordRepeat"]'
    )
    submit_button_locator = '[data-qa-id="register_submit_button"], button[type="submit"]'
    user_email = f"test{datetime.now().strftime('%Y%m%d%H%M%S')}{randint(1000, 9999)}@email.qa"

    page.fill(username_locator, "Жмышенко Валерий Альбертович")
    page.fill(email_locator, user_email)
    page.fill(password_locator, "qwerty123Q")
    page.fill(repeat_password_locator, "qwerty123Q")
    page.click(submit_button_locator)

    page.wait_for_url("**/login")
    expect(page.get_by_role("status").get_by_text("Подтвердите свою почту")).to_be_visible()
