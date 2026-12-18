-- SPDX-License-Identifier: Apache-2.0
PRAGMA foreign_keys = ON;

-- Initial local reference persistence for PBPD core entities.
-- This is a reference adapter, not a production database selection.

CREATE TABLE IF NOT EXISTS projects (
    project_id TEXT PRIMARY KEY,
    current_revision INTEGER NOT NULL CHECK (current_revision >= 1),
    status TEXT NOT NULL,
    project_json TEXT NOT NULL,
    content_digest TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS brief_revisions (
    project_id TEXT NOT NULL REFERENCES projects(project_id),
    revision INTEGER NOT NULL CHECK (revision >= 1),
    brief_json TEXT NOT NULL,
    content_digest TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (project_id, revision)
);

CREATE TABLE IF NOT EXISTS source_assets (
    project_id TEXT NOT NULL REFERENCES projects(project_id),
    revision INTEGER NOT NULL,
    source_id TEXT NOT NULL,
    kind TEXT NOT NULL,
    locator TEXT NOT NULL,
    digest TEXT,
    source_revision TEXT,
    rights_status TEXT NOT NULL,
    source_json TEXT NOT NULL,
    PRIMARY KEY (project_id, revision, source_id),
    FOREIGN KEY (project_id, revision) REFERENCES brief_revisions(project_id, revision)
);

CREATE TABLE IF NOT EXISTS requirements (
    project_id TEXT NOT NULL REFERENCES projects(project_id),
    revision INTEGER NOT NULL,
    requirement_id TEXT NOT NULL,
    kind TEXT NOT NULL,
    statement TEXT NOT NULL,
    priority TEXT NOT NULL,
    status TEXT NOT NULL,
    provenance_json TEXT NOT NULL,
    record_json TEXT NOT NULL,
    PRIMARY KEY (project_id, revision, requirement_id),
    FOREIGN KEY (project_id, revision) REFERENCES brief_revisions(project_id, revision)
);

CREATE TABLE IF NOT EXISTS constraints_register (
    project_id TEXT NOT NULL REFERENCES projects(project_id),
    revision INTEGER NOT NULL,
    constraint_id TEXT NOT NULL,
    kind TEXT NOT NULL,
    hardness TEXT NOT NULL,
    statement TEXT NOT NULL,
    provenance_json TEXT NOT NULL,
    record_json TEXT NOT NULL,
    PRIMARY KEY (project_id, revision, constraint_id),
    FOREIGN KEY (project_id, revision) REFERENCES brief_revisions(project_id, revision)
);

CREATE TABLE IF NOT EXISTS assumptions (
    project_id TEXT NOT NULL REFERENCES projects(project_id),
    revision INTEGER NOT NULL,
    assumption_id TEXT NOT NULL,
    statement TEXT NOT NULL,
    status TEXT NOT NULL,
    provenance_json TEXT NOT NULL,
    record_json TEXT NOT NULL,
    PRIMARY KEY (project_id, revision, assumption_id),
    FOREIGN KEY (project_id, revision) REFERENCES brief_revisions(project_id, revision)
);

CREATE TABLE IF NOT EXISTS planning_baselines (
    baseline_id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES projects(project_id),
    project_revision INTEGER NOT NULL,
    status TEXT NOT NULL,
    digest TEXT NOT NULL,
    plan_json TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id, project_revision) REFERENCES brief_revisions(project_id, revision)
);

CREATE TABLE IF NOT EXISTS tasks (
    baseline_id TEXT NOT NULL REFERENCES planning_baselines(baseline_id),
    task_id TEXT NOT NULL,
    wbs_code TEXT NOT NULL,
    wt01_stage TEXT,
    name TEXT NOT NULL,
    discipline TEXT,
    scope_state TEXT NOT NULL,
    duration_days REAL,
    duration_source TEXT,
    status TEXT NOT NULL,
    task_json TEXT NOT NULL,
    PRIMARY KEY (baseline_id, task_id),
    UNIQUE (baseline_id, wbs_code)
);

CREATE TABLE IF NOT EXISTS task_dependencies (
    baseline_id TEXT NOT NULL,
    predecessor_id TEXT NOT NULL,
    successor_id TEXT NOT NULL,
    dependency_type TEXT NOT NULL,
    lag_days REAL NOT NULL CHECK (lag_days >= 0),
    PRIMARY KEY (baseline_id, predecessor_id, successor_id),
    FOREIGN KEY (baseline_id, predecessor_id) REFERENCES tasks(baseline_id, task_id),
    FOREIGN KEY (baseline_id, successor_id) REFERENCES tasks(baseline_id, task_id),
    CHECK (predecessor_id <> successor_id)
);

CREATE TABLE IF NOT EXISTS milestones (
    baseline_id TEXT NOT NULL REFERENCES planning_baselines(baseline_id),
    milestone_id TEXT NOT NULL,
    wt01_stage TEXT,
    name TEXT NOT NULL,
    target_date TEXT,
    milestone_json TEXT NOT NULL,
    PRIMARY KEY (baseline_id, milestone_id)
);

CREATE TABLE IF NOT EXISTS resources (
    baseline_id TEXT NOT NULL REFERENCES planning_baselines(baseline_id),
    resource_id TEXT NOT NULL,
    name TEXT NOT NULL,
    capacity_units REAL NOT NULL CHECK (capacity_units > 0),
    unit TEXT NOT NULL,
    resource_json TEXT NOT NULL,
    PRIMARY KEY (baseline_id, resource_id)
);

CREATE TABLE IF NOT EXISTS resource_assignments (
    baseline_id TEXT NOT NULL REFERENCES planning_baselines(baseline_id),
    assignment_id TEXT NOT NULL,
    resource_id TEXT NOT NULL,
    task_id TEXT NOT NULL,
    start_day REAL NOT NULL CHECK (start_day >= 0),
    finish_day REAL NOT NULL CHECK (finish_day > start_day),
    units REAL NOT NULL CHECK (units > 0),
    assignment_json TEXT NOT NULL,
    PRIMARY KEY (baseline_id, assignment_id),
    FOREIGN KEY (baseline_id, resource_id) REFERENCES resources(baseline_id, resource_id),
    FOREIGN KEY (baseline_id, task_id) REFERENCES tasks(baseline_id, task_id)
);

CREATE TABLE IF NOT EXISTS cost_lines (
    baseline_id TEXT NOT NULL REFERENCES planning_baselines(baseline_id),
    cost_line_id TEXT NOT NULL,
    quantity TEXT NOT NULL,
    unit TEXT NOT NULL,
    unit_rate TEXT NOT NULL,
    currency TEXT NOT NULL,
    region TEXT NOT NULL,
    rate_date TEXT NOT NULL,
    rate_source TEXT NOT NULL,
    line_json TEXT NOT NULL,
    PRIMARY KEY (baseline_id, cost_line_id)
);

CREATE TABLE IF NOT EXISTS planning_runs (
    run_id TEXT PRIMARY KEY,
    baseline_id TEXT NOT NULL REFERENCES planning_baselines(baseline_id),
    input_digest TEXT NOT NULL,
    output_digest TEXT NOT NULL,
    engine_id TEXT NOT NULL,
    engine_version TEXT NOT NULL,
    idempotency_key TEXT NOT NULL UNIQUE,
    status TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS evidence_records (
    evidence_id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL REFERENCES projects(project_id),
    baseline_id TEXT REFERENCES planning_baselines(baseline_id),
    evidence_type TEXT NOT NULL,
    locator TEXT NOT NULL,
    digest TEXT,
    evidence_state TEXT NOT NULL,
    reviewer_disposition TEXT,
    evidence_json TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_requirements_project ON requirements(project_id, revision);
CREATE INDEX IF NOT EXISTS idx_tasks_baseline_stage ON tasks(baseline_id, wt01_stage);
CREATE INDEX IF NOT EXISTS idx_evidence_project ON evidence_records(project_id, evidence_state);
