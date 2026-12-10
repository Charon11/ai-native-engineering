// Illustrative excerpt of an end-to-end test.
import { test, expect } from '@playwright/test';

test('AC-005: typing an email fragment filters the customer list', async ({ page }) => {
  await page.goto('/customers');
  await page.getByLabel('Email').fill('alice@example');
  await expect(page.getByRole('row', { name: /Alice@Example.com/ })).toBeVisible();
});
