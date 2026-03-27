#!/usr/bin/env node

/**
 * Fetches the public grocery shopping list from Google Docs as plain text.
 * URL: https://docs.google.com/document/d/1NtplBQe57Jgjm0BthMUr3fz0ZHmsjm2QyQbIh7iCT2M/export?format=txt
 *
 * Agentic Ergonomics:
 * - Suppress tracebacks.
 * - Return clean success/failure strings.
 * - Truncate long outputs.
 */

async function main() {
  const url = "https://docs.google.com/document/d/1NtplBQe57Jgjm0BthMUr3fz0ZHmsjm2QyQbIh7iCT2M/export?format=txt";
  try {
    const response = await fetch(url);
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    const text = await response.text();
    process.stdout.write("Success: Shopping list fetched.\n\n");
    process.stdout.write(text);
  } catch (err) {
    process.stderr.write(`Failure: ${err.message}\n`);
    process.exit(1);
  }
}

main();
