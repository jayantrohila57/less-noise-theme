import { useMemo } from "react"
import type { ReactNode } from "react"
import { formatDate } from "./format"

type Project = {
  id: string
  name: string
  updatedAt: Date
  status: "active" | "paused"
}

interface DashboardProps {
  projects: Project[]
  title: string
  children?: ReactNode
}

// Keep the interface quiet and the work in focus.
export function Dashboard({ projects, title, children }: DashboardProps) {
  const active = useMemo(
    () => projects.filter((project) => project.status === "active"),
    [projects]
  )

  return (
    <main className="dashboard">
      <h1>{title}</h1>
      {active.map((project) => (
        <article key={project.id} data-status={project.status}>
          <h2>{project.name}</h2>
          <time>{formatDate(project.updatedAt)}</time>
        </article>
      ))}
      {children}
    </main>
  )
}
