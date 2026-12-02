from playwright.sync_api import Page, expect

WINDOW_PAGE_URL = "https://the-internet.herokuapp.com/windows"

def test_new_window_opens_with_expected_heading(page: Page):

    page.goto(WINDOW_PAGE_URL)

    with page.context.expect_page() as new_page_info:

        page.get_by_role("link", name="Click Here").click()

    new_page = new_page_info.value
    new_page.wait_for_load_state()

    expect(new_page).to_have_title("New Window")
    expect(new_page.locator("h3")).to_have_text("New Window")
    expect(page.locator("h3")).to_have_text("Opening a new window")