// Format dates consistently across the workspace.
export function formatDate(value: Date): string {
  return Intl.DateTimeFormat("en", {
    dateStyle: "medium",
    timeZone: "UTC"
  }).format(value)
}
