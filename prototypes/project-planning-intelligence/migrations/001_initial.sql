-- SPDX-License-Identifier: Apache-2.0
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS projects (
  project_id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  project_type TEXT NOT NULL,
  current_revision TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('DRAFT','ACTIVE','ON_HOLD','COMPLETED','ARCHIVED')),
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS brief_revisions (
  brief_revision_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  revision TEXT NOT NULL,
  brief_json TEXT NOT NULL,
  content_digest TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(project_id, revision)
);

CREATE TABLE IF NOT EXISTS stakeholders (
  stakeholder_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  role TEXT NOT NULL,
  organization_context TEXT,
  decision_scope TEXT,
  source_evidence_id TEXT
);

CREATE TABLE IF NOT EXISTS requirements (
  requirement_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  description TEXT NOT NULL,
  category TEXT NOT NULL,
  priority TEXT NOT NULL,
  evidence_state TEXT NOT NULL,
  source_refs_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS constraints_register (
  constraint_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  category TEXT NOT NULL,
  description TEXT NOT NULL,
  strength TEXT NOT NULL,
  state TEXT NOT NULL,
  value TEXT,
  unit TEXT
);

CREATE TABLE IF NOT EXISTS assumptions (
  assumption_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  statement TEXT NOT NULL,
  impact TEXT NOT NULL,
  confidence TEXT NOT NULL,
  validation_required INTEGER NOT NULL CHECK (validation_required IN (0,1))
);

CREATE TABLE IF NOT EXISTS site_context (
  site_context_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  location TEXT,
  jurisdiction TEXT,
  coordinate_reference TEXT,
  unit_system TEXT,
  source_refs_json TEXT NOT NULL,
  evidence_state TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS design_alternatives (
  alternative_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  revision TEXT NOT NULL,
  title TEXT NOT NULL,
  description TEXT NOT NULL,
  requirement_trace_json TEXT NOT NULL,
  tradeoff_json TEXT NOT NULL,
  disposition TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS plans (
  plan_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  baseline_revision TEXT NOT NULL,
  template_id TEXT NOT NULL,
  template_version TEXT NOT NULL,
  status TEXT NOT NULL,
  digest TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS work_packages (
  work_package_id TEXT PRIMARY KEY,
  plan_id TEXT NOT NULL REFERENCES plans(plan_id),
  parent_work_package_id TEXT REFERENCES work_packages(work_package_id),
  wbs_code TEXT NOT NULL,
  title TEXT NOT NULL,
  stage_id TEXT NOT NULL,
  scope_state TEXT NOT NULL,
  acceptance_json TEXT NOT NULL,
  UNIQUE(plan_id, wbs_code)
);

CREATE TABLE IF NOT EXISTS tasks (
  task_id TEXT PRIMARY KEY,
  plan_id TEXT NOT NULL REFERENCES plans(plan_id),
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  wbs_code TEXT NOT NULL,
  stage_id TEXT NOT NULL,
  title TEXT NOT NULL,
  scope_state TEXT NOT NULL CHECK (scope_state IN ('IN_SCOPE','OUT_OF_SCOPE','UNCONFIRMED')),
  status TEXT NOT NULL,
  duration_json TEXT,
  resource_needs_json TEXT NOT NULL DEFAULT '[]',
  inputs_json TEXT NOT NULL DEFAULT '[]',
  outputs_json TEXT NOT NULL DEFAULT '[]',
  acceptance_json TEXT NOT NULL DEFAULT '[]',
  requirement_ids_json TEXT NOT NULL DEFAULT '[]'
);

CREATE TABLE IF NOT EXISTS task_dependencies (
  plan_id TEXT NOT NULL REFERENCES plans(plan_id),
  predecessor_task_id TEXT NOT NULL REFERENCES tasks(task_id),
  successor_task_id TEXT NOT NULL REFERENCES tasks(task_id),
  dependency_type TEXT NOT NULL DEFAULT 'FINISH_TO_START',
  lag_days TEXT NOT NULL DEFAULT '0',
  PRIMARY KEY(plan_id, predecessor_task_id, successor_task_id),
  CHECK(predecessor_task_id <> successor_task_id)
);

CREATE TABLE IF NOT EXISTS milestones (
  milestone_id TEXT PRIMARY KEY,
  plan_id TEXT NOT NULL REFERENCES plans(plan_id),
  stage_id TEXT NOT NULL,
  title TEXT NOT NULL,
  exit_criteria_json TEXT NOT NULL,
  evidence_required_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS resource_profiles (
  resource_profile_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  resource_type TEXT NOT NULL,
  capacity TEXT NOT NULL,
  unit TEXT NOT NULL,
  availability_json TEXT NOT NULL,
  source_refs_json TEXT NOT NULL,
  evidence_state TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS resource_assignments (
  assignment_id TEXT PRIMARY KEY,
  plan_id TEXT NOT NULL REFERENCES plans(plan_id),
  task_id TEXT NOT NULL REFERENCES tasks(task_id),
  resource_profile_id TEXT REFERENCES resource_profiles(resource_profile_id),
  resource_type TEXT NOT NULL,
  quantity TEXT NOT NULL,
  unit TEXT NOT NULL,
  start_offset_days TEXT,
  finish_offset_days TEXT
);

CREATE TABLE IF NOT EXISTS cost_items (
  cost_item_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  plan_id TEXT REFERENCES plans(plan_id),
  task_id TEXT REFERENCES tasks(task_id),
  description TEXT NOT NULL,
  quantity TEXT NOT NULL,
  unit TEXT NOT NULL,
  unit_rate TEXT,
  currency TEXT NOT NULL,
  region TEXT,
  price_date TEXT,
  price_source_ref TEXT,
  evidence_state TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS risks (
  risk_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  plan_id TEXT REFERENCES plans(plan_id),
  description TEXT NOT NULL,
  likelihood TEXT NOT NULL,
  impact TEXT NOT NULL,
  mitigation TEXT,
  state TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS standards_applicability (
  applicability_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  jurisdiction TEXT,
  issuer TEXT,
  standard_id TEXT,
  edition TEXT,
  official_locator TEXT,
  rights_state TEXT NOT NULL,
  applicability_state TEXT NOT NULL,
  reviewer_disposition TEXT
);

CREATE TABLE IF NOT EXISTS deliverables (
  deliverable_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  plan_id TEXT REFERENCES plans(plan_id),
  task_id TEXT REFERENCES tasks(task_id),
  title TEXT NOT NULL,
  revision TEXT NOT NULL,
  status TEXT NOT NULL,
  source_model_revision TEXT,
  digest TEXT,
  acceptance_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS decisions (
  decision_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  plan_id TEXT REFERENCES plans(plan_id),
  decision_type TEXT NOT NULL,
  decision TEXT NOT NULL,
  rationale TEXT NOT NULL,
  authority_role TEXT NOT NULL,
  approval_receipt_ref TEXT,
  decided_at TEXT,
  evidence_refs_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS evidence_records (
  evidence_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  plan_id TEXT REFERENCES plans(plan_id),
  task_id TEXT REFERENCES tasks(task_id),
  evidence_type TEXT NOT NULL,
  locator TEXT NOT NULL,
  sha256 TEXT,
  observed_at TEXT,
  source_authority TEXT,
  evidence_state TEXT NOT NULL,
  reviewer_disposition TEXT
);

CREATE TABLE IF NOT EXISTS planning_runs (
  plan_id TEXT PRIMARY KEY REFERENCES plans(plan_id),
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  baseline_revision TEXT NOT NULL,
  template_id TEXT NOT NULL,
  template_version TEXT NOT NULL,
  status TEXT NOT NULL,
  input_digest TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS schedule_snapshots (
  schedule_id TEXT PRIMARY KEY,
  plan_id TEXT NOT NULL REFERENCES plans(plan_id),
  scenario TEXT NOT NULL,
  status TEXT NOT NULL,
  project_duration_min TEXT,
  project_duration_likely TEXT,
  project_duration_max TEXT,
  critical_path_json TEXT NOT NULL,
  assumptions_json TEXT NOT NULL,
  source_digest TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS resource_assessments (
  assessment_id TEXT PRIMARY KEY,
  plan_id TEXT NOT NULL REFERENCES plans(plan_id),
  status TEXT NOT NULL,
  peak_demand_json TEXT NOT NULL,
  missing_capacity_json TEXT NOT NULL,
  overloads_json TEXT NOT NULL,
  source_digest TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS cost_estimates (
  estimate_id TEXT PRIMARY KEY,
  plan_id TEXT NOT NULL REFERENCES plans(plan_id),
  status TEXT NOT NULL,
  currency TEXT NOT NULL,
  priced_subtotal TEXT NOT NULL,
  unpriced_items_json TEXT NOT NULL,
  region TEXT,
  price_dates_json TEXT NOT NULL,
  source_digest TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS bim_change_proposals (
  proposal_id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL REFERENCES projects(project_id),
  plan_id TEXT NOT NULL REFERENCES plans(plan_id),
  target_model_revision TEXT NOT NULL,
  state TEXT NOT NULL,
  input_digest TEXT NOT NULL,
  approval_receipt_ref TEXT,
  changes_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS bim_execution_receipts (
  receipt_id TEXT PRIMARY KEY,
  proposal_id TEXT NOT NULL REFERENCES bim_change_proposals(proposal_id),
  status TEXT NOT NULL,
  adapter_id TEXT,
  adapter_version TEXT,
  idempotency_key TEXT NOT NULL,
  baseline_revision TEXT NOT NULL,
  input_digest TEXT NOT NULL,
  output_digest TEXT,
  attempt INTEGER NOT NULL,
  reason TEXT,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(proposal_id, idempotency_key, attempt)
);

CREATE INDEX IF NOT EXISTS idx_requirements_project ON requirements(project_id);
CREATE INDEX IF NOT EXISTS idx_tasks_plan_stage ON tasks(plan_id, stage_id);
CREATE INDEX IF NOT EXISTS idx_evidence_project ON evidence_records(project_id, evidence_state);
CREATE INDEX IF NOT EXISTS idx_cost_items_project ON cost_items(project_id, currency, region);
