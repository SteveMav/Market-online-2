import { test, expect } from '@playwright/test';

test.describe('Smoke Test', () => {
    test('should load homepage and verify title', async ({ page }) => {
        await page.goto('/');

        // User requested to accept 'Create Next App' as title for initial setup
        await expect(page).toHaveTitle(/Create Next App/i);

        // Optional: Check if main content exists to ensure it's not a white screen
        // await expect(page.locator('main')).toBeVisible(); 
    });

    // Disabled for initial setup phase (Story 1.1)
    /*
    test('should create user and login', async ({ page, userFactory }) => {
      // Create test user
      const user = await userFactory.createUser();
  
      // Login
      await page.goto('/auth/login');
      // await page.fill('[data-testid="email-input"]', user.email);
      // await page.fill('[data-testid="password-input"]', user.password);
      // await page.click('[data-testid="login-button"]');
  
      // Assert login success
      // await expect(page.locator('[data-testid="user-menu"]')).toBeVisible();
    });
    */
});
