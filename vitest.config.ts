import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    include: ['tests/unit/**/*.test.ts'],
    // Fail on unhandled errors and keep runs strict, like the agent-factory test suite.
    passWithNoTests: false,
  },
});
