from playwright.sync_api import Page, expect


def test_codegen_demoqa_text_box(page: Page):
    page.goto("https://demoqa.com/text-box")
    page.get_by_placeholder("Full Name").click()
    page.get_by_placeholder("Full Name").fill("Codegen User")
    page.get_by_placeholder("name@example.com").click()
    page.get_by_placeholder("name@example.com").fill("codegen.user@example.com")
    page.locator("#currentAddress").click()
    page.locator("#currentAddress").fill("Codegen Current Address")
    page.locator("#permanentAddress").click()
    page.locator("#permanentAddress").fill("Codegen Permanent Address")
    page.get_by_role("button", name="Submit").click()

    expect(page.locator("#output #name")).to_have_text("Name:Codegen User")
    expect(page.locator("#output #email")).to_have_text("Email:codegen.user@example.com")
    expect(page.locator("#output #currentAddress")).to_have_text(
        "Current Address :Codegen Current Address"
    )
    expect(page.locator("#output #permanentAddress")).to_have_text(
        "Permananet Address :Codegen Permanent Address"
    )
