import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';

// Guards docs/05-content-guide.md: no phone numbers anywhere that gets published or committed.
const ROOTS = ['src', 'public', 'docs', 'README.md', 'astro.config.mjs'];
const TEXT_FILE = /\.(astro|ts|js|mjs|json|md|css|html|svg|txt|ya?ml)$/;
// Australian mobile numbers in common formats: 04xx xxx xxx, 04xxxxxxxx, +61 4xx xxx xxx.
const AU_MOBILE = /(?:\+?61[\s-]?|0)4\d{2}[\s-]?\d{3}[\s-]?\d{3}/;

function files(path: string): string[] {
  if (statSync(path).isFile()) return [path];
  return readdirSync(path).flatMap((name) => files(join(path, name)));
}

export function findPhoneNumbers(text: string): boolean {
  return AU_MOBILE.test(text);
}

describe('content safety', () => {
  it('detects common Australian mobile formats', () => {
    expect(findPhoneNumbers('call 0400 000 000')).toBe(true);
    expect(findPhoneNumbers('call 0400000000')).toBe(true);
    expect(findPhoneNumbers('call +61 400 000 000')).toBe(true);
    expect(findPhoneNumbers('released 2026, 20% faster, 23,000 matches')).toBe(false);
  });

  it('finds no phone numbers in published or committed content', () => {
    const offenders = ROOTS.flatMap(files)
      .filter((f) => TEXT_FILE.test(f))
      .filter((f) => findPhoneNumbers(readFileSync(f, 'utf8')));
    expect(offenders).toEqual([]);
  });
});
