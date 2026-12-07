from playwright.sync_api import Page, expect

URL = "http://127.0.0.1:5000"


def test_check_out_available_book(page: Page):
    page.goto(URL)
    page.get_by_role("link", name="Books", exact=True).click()
    expect(page).to_have_url(f"{URL}/ui/books")

    page.fill('input[name="title"]', "Checkout Book")
    page.fill('input[name="author"]', "Test Author")
    page.fill('input[name="isbn"]', "9780123456786")
    page.fill('input[name="total_copies"]', "1")
    page.get_by_role("button", name="Add Book").click()

    book_row = page.locator("table tr", has_text="Checkout Book").last
    expect(book_row).to_be_visible()
    book_id = book_row.locator("td:first-child").inner_text()
    expect(book_row.locator("td:nth-child(6)")).to_have_text("1")

    page.get_by_role("link", name="Members", exact=True).click()
    page.fill('input[name="name"]', "Checkout Member")
    page.fill('input[name="email"]', "checkout@example.com")
    page.get_by_role("button", name="Add Member").click()

    member_row = page.locator("table tr", has_text="checkout@example.com").last
    expect(member_row).to_be_visible()
    member_id = member_row.locator("td:first-child").inner_text()

    page.get_by_role("link", name="Loans", exact=True).click()
    page.fill('input[name="book_id"]', book_id)
    page.fill('input[name="member_id"]', member_id)
    page.get_by_role("button", name="Check Out").click()

    loan_row = page.locator("table tr").last
    expect(loan_row.locator("td:nth-child(2)")).to_have_text(book_id)
    expect(loan_row.locator("td:nth-child(3)")).to_have_text(member_id)
    expect(loan_row.get_by_role("button", name="Return")).to_be_visible()

    page.get_by_role("link", name="Books", exact=True).click()
    expect(book_row.locator("td:nth-child(6)")).to_have_text("0")


def test_reject_checkout_for_missing_book(page: Page):
    page.goto(f"{URL}/ui/members")
    page.fill('input[name="name"]', "Missing Book Member")
    page.fill('input[name="email"]', "missing-book@example.com")
    page.get_by_role("button", name="Add Member").click()

    member_row = page.locator("table tr", has_text="missing-book@example.com").last
    expect(member_row).to_be_visible()
    member_id = member_row.locator("td:first-child").inner_text()

    page.get_by_role("link", name="Loans", exact=True).click()
    rows = page.locator("table tr")
    loan_count = rows.count()
    page.fill('input[name="book_id"]', "-1")
    page.fill('input[name="member_id"]', member_id)
    page.get_by_role("button", name="Check Out").click()

    expect(page).to_have_url(f"{URL}/ui/loans")
    expect(page.locator('input[name="book_id"]')).to_have_value("")
    expect(rows).to_have_count(loan_count)
