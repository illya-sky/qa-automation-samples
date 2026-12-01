import { test, expect, type Page } from '@playwright/test'

test.use({ baseURL: 'https://www.saucedemo.com' })

async function login(page: Page, user: string) {
  await page.goto('/')
  await page.locator('[data-test="username"]').fill(user)
  await page.locator('[data-test="password"]').fill('secret_sauce')
  await page.locator('[data-test="login-button"]').click()
}

test.describe('login and cart', () => {
  test('TC-01 standard user sees the products page', async ({ page }) => {
    await login(page, 'standard_user')
    await expect(page).toHaveURL(/inventory\.html/)
    await expect(page.locator('[data-test="inventory-item"]')).toHaveCount(6)
  })

  test('TC-02 locked out user gets an error', async ({ page }) => {
    await login(page, 'locked_out_user')
    await expect(page.locator('[data-test="error"]')).toContainText('locked out')
    await expect(page).not.toHaveURL(/inventory\.html/)
  })

  test('TC-04 add to cart updates the badge', async ({ page }) => {
    await login(page, 'standard_user')
    await page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    await expect(page.locator('[data-test="shopping-cart-badge"]')).toHaveText('1')
    await expect(page.locator('[data-test="remove-sauce-labs-backpack"]')).toBeVisible()
  })
})
