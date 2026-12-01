from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com"


class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def login(self, user: str, password: str = "secret_sauce"):
        self.page.goto(BASE_URL)
        self.page.locator('[data-test="username"]').fill(user)
        self.page.locator('[data-test="password"]').fill(password)
        self.page.locator('[data-test="login-button"]').click()


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page

    def add_backpack_and_open_checkout(self):
        self.page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
        self.page.locator('[data-test="shopping-cart-link"]').click()
        self.page.locator('[data-test="checkout"]').click()

    def fill_info(self, first: str, last: str, zip_code: str):
        self.page.locator('[data-test="firstName"]').fill(first)
        self.page.locator('[data-test="lastName"]').fill(last)
        self.page.locator('[data-test="postalCode"]').fill(zip_code)
        self.page.locator('[data-test="continue"]').click()

    def finish(self):
        self.page.locator('[data-test="finish"]').click()


def test_tc08_order_with_one_product(page: Page):
    LoginPage(page).login("standard_user")
    checkout = CheckoutPage(page)
    checkout.add_backpack_and_open_checkout()
    checkout.fill_info("John", "Doe", "50-001")

    expect(page.locator('[data-test="subtotal-label"]')).to_have_text("Item total: $29.99")
    expect(page.locator('[data-test="tax-label"]')).to_have_text("Tax: $2.40")
    expect(page.locator('[data-test="total-label"]')).to_have_text("Total: $32.39")

    checkout.finish()
    expect(page.locator('[data-test="complete-header"]')).to_have_text("Thank you for your order!")
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_count(0)
