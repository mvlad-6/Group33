from playwright.sync_api import Page, expect

URL = "http://127.0.0.1:5000"

def test_add_and_delete_book(page: Page):
    page.goto(URL)
    page.get_by_role("link", name = "Books", exact = True).click()
    expect(page).to_have_url(f"{URL}/ui/books")

    page.fill('input[name="title"]', "The Book")
    page.fill('input[name="author"]', "Donald Mcdonald")
    page.fill('input[name="isbn"]', "0987654321")
    page.fill('input[name="total_copies"]', "3")
    page.get_by_role("button", name = "Add Book").click()

    row = page.locator("table tr", has_text = "The Book")
    expect(row).to_be_visible()
    expect(row).to_contain_text("Donald Mcdonald")
    expect(row).to_contain_text("3")

    row.get_by_role("button", name = "Delete").click()
    expect(page.locator("table tr", has_text = "The Book")).to_have_count(0)

def test_add_book_zero_copies(page: Page):
    page.goto(f"{URL}/ui/books")

    page.fill('input[name="title"]', "Empty Book")
    page.fill('input[name="author"]', "Test Author")
    page.fill('input[name="isbn"]', "1231231230")
    copies = page.locator('input[name = "total_copies"]')
    copies.fill("0")
    page.get_by_role("button", name = "Add Book").click()

    assert copies.evaluate("el => el.checkValidity()") is False
    expect(page.locator("table tr", has_text = "Empty Book")).to_have_count(0)

