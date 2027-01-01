// Synthetic correction: keep the existing authority and version checks; guard lifecycle.
const roles = { active: "operator", completed: "operator", cancelled: "owner" };
const allowed = { pending: ["active", "cancelled"], active: ["completed", "cancelled"], completed: [], cancelled: [] };

export function transition(record, event) {
  if (record.version !== event.expectedVersion) return record;
  if (!Object.hasOwn(roles, event.next) || roles[event.next] !== event.actor) return record;
  if (!Object.hasOwn(allowed, record.state) || !allowed[record.state].includes(event.next)) return record;
  return { state: event.next, version: record.version + 1 };
}
