// Real screen-reader pass over key live pages (founder decision, Dec 13, 2026: "accessibility testing with actual
// assistive technologies"). VoiceOver on macOS with WebKit and NVDA on Windows with Chromium, driven by Guidepup.
// It records what the screen reader actually says while a user steps through each page, and checks a few things a
// listener depends on. It never submits a form or follows a payment link. It does not replace testing by people who
// use screen readers every day; it gives them, and us, a record to start from.
import { voiceOverTest, nvdaTest } from '@guidepup/playwright';
import fs from 'node:fs';
import { expect } from '@playwright/test';

const READER = process.env.SR || 'voiceover';
const test = READER === 'nvda' ? nvdaTest : voiceOverTest;
const BASE = process.env.BASE_URL || 'https://theeconomicnode.com';
const OUT = process.env.SR_OUT || 'sr-report.md';
const STEPS = Number(process.env.SR_STEPS || 70);

// Each page: what a listener must hear within the first steps (case-insensitive substrings).
const PAGES = [
  { path: '/', expect: ['The Economic Node', 'heading'] },
  { path: '/research/does-anyone-price-in-bitcoin/', expect: ['Does anyone price in bitcoin', 'The finding in one sentence', 'In 30 seconds'] },
  { path: '/research/', expect: ['heading'] },
  { path: '/contact/', expect: ['Contact', 'research@theeconomicnode.com'] },
];

test.describe.configure({ mode: 'serial' });
fs.writeFileSync(OUT, `## Screen reader pass: ${READER === 'nvda' ? 'NVDA + Chromium (Windows)' : 'VoiceOver + WebKit (macOS)'}\n\n`);

for (const p of PAGES) {
  const body = async (page, reader) => {
    await page.goto(BASE + p.path, { waitUntil: 'load' });
    await reader.navigateToWebContent();
    for (let i = 0; i < STEPS; i++) await reader.next();
    const log = await reader.spokenPhraseLog();
    const said = log.join('\n').toLowerCase();
    const missing = p.expect.filter(x => !said.includes(x.toLowerCase()));
    // Headings by the reader's own heading navigation, from the top.
    await page.goto(BASE + p.path, { waitUntil: 'load' });
    await reader.navigateToWebContent();
    await reader.clearSpokenPhraseLog();
    for (let i = 0; i < 12; i++) {
      if (READER === 'nvda') await reader.perform(reader.keyboardCommands.moveToNextHeading);
      else await reader.perform(reader.keyboardCommands.findNextHeading);
    }
    const heads = await reader.spokenPhraseLog();
    fs.appendFileSync(OUT, `### ${p.path}\n\n${missing.length ? '**Not heard:** ' + missing.join(', ') : 'All expected phrases heard.'}\n\n`
      + `<details><summary>Headings as announced (${heads.length})</summary>\n\n` + heads.map(h => `- ${h.replace(/\n/g, ' ')}`).join('\n')
      + `\n\n</details>\n\n<details><summary>First ${STEPS} steps as spoken</summary>\n\n` + log.map(h => `- ${h.replace(/\n/g, ' ')}`).join('\n') + '\n\n</details>\n\n');
    expect(missing, `not heard on ${p.path}`).toEqual([]);
  };
  // Playwright needs the fixtures named in the signature, so one test form per reader.
  if (READER === 'nvda') test(`nvda ${p.path}`, async ({ page, nvda }) => body(page, nvda));
  else test(`voiceover ${p.path}`, async ({ page, voiceOver }) => body(page, voiceOver));
}
