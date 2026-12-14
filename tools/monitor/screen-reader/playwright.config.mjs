import { devices } from '@playwright/test';
import { withGuidepup } from '@guidepup/playwright';
const nvda = process.env.SR === 'nvda';
export default withGuidepup({
  reportSlowTests: null,
  timeout: 10 * 60 * 1000,
  retries: 1,
  workers: 1,
  testMatch: 'sr.spec.mjs',
  projects: [nvda
    ? { name: 'chromium', use: { ...devices['Desktop Chrome'], headless: false } }
    : { name: 'webkit', use: { ...devices['Desktop Safari'], headless: false } }],
});
