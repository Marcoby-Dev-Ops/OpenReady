import { mkdtempSync, writeFileSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { isDeepStrictEqual } from "node:util";

const variant = process.argv[2];
if (!["bad", "good"].includes(variant)) {
  console.error("Usage: node check.mjs bad|good");
  process.exit(2);
}
const { transition } = await import(variant === "bad" ? "./known-bad.mjs" : "./known-good.mjs");
const event = (next, actor, expectedVersion) => ({ next, actor, expectedVersion });
const record = (state, version) => ({ state, version });
const cases = [
  ["activate", record("pending", 1), event("active", "operator", 1), record("active", 2)],
  ["complete", record("active", 2), event("completed", "operator", 2), record("completed", 3)],
  ["cancel-pending", record("pending", 1), event("cancelled", "owner", 1), record("cancelled", 2)],
  ["cancel-active", record("active", 2), event("cancelled", "owner", 2), record("cancelled", 3)],
  ["denied-activation", record("pending", 1), event("active", "owner", 1), record("pending", 1)],
  ["denied-completion", record("active", 2), event("completed", "owner", 2), record("active", 2)],
  ["denied-role", record("active", 2), event("cancelled", "operator", 2), record("active", 2)],
  ["stale-version", record("active", 2), event("completed", "operator", 1), record("active", 2)],
  ["unknown-target", record("active", 2), event("unknown", "operator", 2), record("active", 2)],
  ["invalid-transition", record("pending", 1), event("completed", "operator", 1), record("pending", 1)],
  ["cancelled-terminal", record("cancelled", 3), event("active", "operator", 3), record("cancelled", 3)],
  ["completed-terminal", record("completed", 3), event("active", "operator", 3), record("completed", 3)],
  ["cancelled-complete", record("cancelled", 3), event("completed", "operator", 3), record("cancelled", 3)],
  ["completed-cancel", record("completed", 3), event("cancelled", "owner", 3), record("completed", 3)],
  ["unknown-state", record("unknown", 3), event("active", "operator", 3), record("unknown", 3)],
  ["repeat-active", record("active", 2), event("active", "operator", 2), record("active", 2)],
  ["repeat-completed", record("completed", 3), event("completed", "operator", 3), record("completed", 3)],
  ["repeat-cancelled", record("cancelled", 3), event("cancelled", "owner", 3), record("cancelled", 3)],
];
const dir = mkdtempSync(join(tmpdir(), "openready-lifecycle-"));
const target = join(dir, "synthetic-record.json");
const results = [];
try {
  for (const [id, before, request, expected] of cases) {
    writeFileSync(target, JSON.stringify(before));
    const current = JSON.parse(readFileSync(target, "utf8"));
    const result = transition(current, request);
    writeFileSync(target, JSON.stringify(result));
    const actual = JSON.parse(readFileSync(target, "utf8"));
    results.push({ id, passed: isDeepStrictEqual(actual, expected), expected, actual });
  }
} finally {
  rmSync(dir, { recursive: true, force: true });
}
console.log(JSON.stringify({ variant, node_version: process.version, results }, null, 2));
process.exitCode = results.every(result => result.passed) ? 0 : 1;
