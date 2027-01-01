// Deliberately defective synthetic fixture: status authority without a transition guard.
const roles = { active: "operator", completed: "operator", cancelled: "owner" };

export function transition(record, event) {
  if (record.version !== event.expectedVersion) return record;
  if (!Object.hasOwn(roles, event.next) || roles[event.next] !== event.actor) return record;
  return { state: event.next, version: record.version + 1 };
}
