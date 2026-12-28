import { test, expect } from '@playwright/test';

// Temporary capture (round-3 review, R1-m5): the plan card of the Agent page with a saved paper
// plan and its built_with line, on the no-key stack. Not part of the suite; removed after use.
const PAPER_PDF = '/Users/macstudio/Downloads/meta2banalyst/papers/oral_multiomics_2025.pdf';
const OUT = process.env.CAPTURE_OUT || '/tmp/m2b_dev/plan_card.png';

test('capture the plan card', async ({ page }) => {
  test.setTimeout(300_000);
  await page.setViewportSize({ width: 1200, height: parseInt(process.env.CAPTURE_H || '3400', 10) });
  await page.goto('/login');
  await page.locator('#username').fill('student01');
  await page.locator('#password').fill('Meta2b-2026');
  await page.getByRole('button', { name: /sign in/i }).click();
  await page.waitForURL((url) => !url.pathname.includes('/login'), { timeout: 10000 });
  await page.goto('/agent');
  await page.getByTestId('select-demo-dataset').click();
  await page.getByRole('option', { name: /^Multi-omics/ }).click();
  await expect(page.getByText(/Demo dataset "Multi-omics" is ready/)).toBeVisible({ timeout: 120_000 });
  await expect(page.getByRole('button', { name: /Plan from paper/i })).toBeEnabled();
  await page.locator('input[type="file"][accept=".pdf"]').setInputFiles(PAPER_PDF);
  const review = page.getByText('Review the steps below, then confirm to run:');
  const err = page.getByText(/❌ Error:/);
  await expect(review.or(err)).toBeVisible({ timeout: 240_000 });
  await expect(err).toHaveCount(0);
  const head = page.getByText(/Saved plan/).first();
  await head.scrollIntoViewIfNeeded();
  const confirm = page.getByRole('button', { name: /Confirm & Run/i }).first();
  await confirm.scrollIntoViewIfNeeded();
  await page.waitForTimeout(600);
  const a = await head.boundingBox();
  const b = await confirm.boundingBox();
  const text = await page.locator('body').innerText();
  const i = text.indexOf('Saved plan');
  console.log('CARD TEXT >>>\n' + text.slice(Math.max(0, i - 80), i + 1600) + '\n<<< CARD TEXT');
  if (a && b) {
    const clip = { x: Math.max(0, a.x - 40), y: Math.max(0, a.y - 40), width: Math.min(1200 - Math.max(0, a.x - 40), 1120), height: b.y + b.height + 40 - Math.max(0, a.y - 40) };
    await page.screenshot({ path: OUT, clip, fullPage: true });
    console.log('clip', JSON.stringify(clip));
  } else {
    await page.screenshot({ path: OUT, fullPage: true });
  }
});
