from playwright.sync_api import Page, expect

IFRAME_PAGE_URL = "https://the-internet.herokuapp.com/iframe"
IFRAME_SELECTOR = "#mce_0_ifr"
EDITOR_BODY = "#tinymce"
TEXT = "Hello from Playwright"

def test_type_text_inside_iframe(page:Page):
    page.goto(IFRAME_PAGE_URL)

    frame = page.frame_locator(IFRAME_SELECTOR)
    editor = frame.locator(EDITOR_BODY)

    editor.fill(TEXT)

    expect(editor).to_have_text(TEXT)


def test_iframe_body_not_visible_from_main_page(page: Page):

    page.goto(IFRAME_PAGE_URL)

    expect(page.locator(IFRAME_SELECTOR)).to_be_visible()

    assert page.locator(EDITOR_BODY).count() == 0


def test_clear_text_inside_iframe(page: Page):
    page.goto(IFRAME_PAGE_URL)

    frame = page.frame_locator(IFRAME_SELECTOR)
    editor = frame.locator(EDITOR_BODY)

    editor.fill("first draft")
    expect(editor).to_have_text("first draft")

    editor.fill("")
    expect(editor).to_have_text("")


