// A deliberately invalid assignment shows native diagnostics.
type Status = "ready" | "pending" | "failed"

interface Build {
  name: string
  status: Status
  duration: number
}

const latest: Build = {
  name: "Theme validation",
  status: "completed",
  duration: 120
}

export function summarize(build: Build) {
  return `${build.name}: ${build.status}`
}

console.log(summarize(latest))
