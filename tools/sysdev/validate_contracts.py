# SPDX-License-Identifier: Apache-2.0
"""Validate typed SYSDEV contracts, valid/invalid fixtures and OHPI mapping."""
import argparse
import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT=Path(__file__).resolve().parents[2]
CONTRACTS=ROOT/"tools"/"sysdev"/"contracts"
OHPI=ROOT/"plugins"/"bim-salabim-sysdev"/"references"/"open-horizon-intelligence"
SCHEMAS=("intent","source","requirement","work-package","decision","authorization-reference","execution-receipt","evidence","lifecycle-state")
EXPECTED={f"OHPI-SD-{i:02d}" for i in range(1,13)}

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def validate(report_path=None):
    errors=[]
    index=read(CONTRACTS/"contract-index.json")
    ownership=read(CONTRACTS/"ownership-map.json")
    matrix=read(CONTRACTS/"domain-oracle-matrix.json")
    domain_map=read(OHPI/"domain-map.json")
    if index.get("status")!="CANDIDATE_PENDING_INDEPENDENT_TECHNICAL_REVIEW":
        errors.append("contract index must remain pending independent review")
    if len(index.get("contracts",[]))!=9:
        errors.append("contract index must enumerate nine typed envelopes")
    for name in SCHEMAS:
        schema=read(CONTRACTS/f"{name}.schema.json")
        Draft202012Validator.check_schema(schema)
        validator=Draft202012Validator(schema,format_checker=FormatChecker())
        positive=read(CONTRACTS/"fixtures"/"valid"/f"{name}.json")
        negative=read(CONTRACTS/"fixtures"/"invalid"/f"{name}.json")
        if list(validator.iter_errors(positive)):
            errors.append(f"positive fixture {name} rejected")
        if not list(validator.iter_errors(negative)):
            errors.append(f"negative fixture {name} unexpectedly validates")
    domain_map_schema = read(OHPI / "domain-contract.schema.json")
    Draft202012Validator.check_schema(domain_map_schema)
    domain_map_errors = list(Draft202012Validator(domain_map_schema, format_checker=FormatChecker()).iter_errors(domain_map))
    if domain_map_errors:
        errors.append("OHPI domain-map schema validation failed: " + domain_map_errors[0].message)

    matrix_by_id={row.get("domain_id"):row for row in matrix.get("domains",[])}
    map_by_id={row.get("id"):row for row in domain_map.get("domains",[])}
    if set(matrix_by_id)!=EXPECTED or set(map_by_id)!=EXPECTED or len(matrix.get("domains",[]))!=12:
        errors.append("matrix and OHPI map must each contain exactly 12 unique profiles")
    for domain_id,row in matrix_by_id.items():
        if row.get("acceptance_oracle")!=map_by_id.get(domain_id,{}).get("oracle"):
            errors.append(f"{domain_id}: oracle differs from OHPI map")
        for field in ("owner_role","lead_skill_family","skill_families","supported_scope","activation_triggers","inputs","outputs","dependencies","permission_boundary","failure_behavior","acceptance_criteria","evidence_requirements"):
            if not row.get(field):
                errors.append(f"{domain_id}: missing {field}")
    records={row.get("contract"):row for row in ownership.get("record_ownership",[])}
    expected={"Intent","Source","Requirement","WorkPackage","Decision","AuthorizationReference","ExecutionReceipt","Evidence","LifecycleState"}
    if set(records)!=expected:
        errors.append("ownership map must assign all nine envelopes")
    if "HSO when accepted" not in records.get("ExecutionReceipt",{}).get("execution_ledger_owner",""):
        errors.append("execution receipt must preserve HSO Action Ledger ownership")
    if "no local" not in records.get("ExecutionReceipt",{}).get("execution_ledger_owner",""):
        errors.append("execution receipt must prohibit local ledger")
    authorities={x.get("concern"):x.get("owner") for x in ownership.get("authorities",[])}
    if authorities.get("human_approval_authority")!="GOV-01" or authorities.get("product_local_routing")!="BSO-00" or authorities.get("capability_identity_and_lifecycle_registry")!="HSAR":
        errors.append("authority map diverges from GOV-01/BSO-00/HSAR ownership")
    legacy=read(ROOT/"docs"/"contracts"/"execution-input-contract.json")
    if legacy.get("schema_version")!="1.0.0" or len(legacy.get("contracts",[]))!=27:
        errors.append("existing 27-field execution input contract must remain v1.0.0")
    if report_path:
        report=read(Path(report_path))
        report_schema=read(CONTRACTS/"readonly-slice-run.schema.json")
        Draft202012Validator.check_schema(report_schema)
        issues=list(Draft202012Validator(report_schema,format_checker=FormatChecker()).iter_errors(report))
        if issues:
            errors.append("read-only report schema error: "+issues[0].message)
        if report.get("execution",{}).get("repository_unchanged") is not True:
            errors.append("read-only report did not prove unchanged repository state")
        if report.get("route",{}).get("host_invocation")!="NOT_VERIFIED":
            errors.append("reference runner must not claim native host invocation")
        execution = report.get("execution", {})
        if execution.get("state_before") != execution.get("state_after"):
            errors.append("read-only report before/after repository state differs")
        evidence_rows = report.get("analysis", {}).get("evidence_pointers", [])
        evidence_by_id = {row.get("evidence_id"): row for row in evidence_rows if row.get("evidence_id")}
        if not report.get("requirements") or any(not row.get("source_evidence_ids") for row in report["requirements"]):
            errors.append("each requirement must bind to source revision evidence")
        for requirement in report.get("requirements", []):
            missing_ids = set(requirement.get("source_evidence_ids", [])) - set(evidence_by_id)
            if missing_ids:
                errors.append(f"{requirement.get('requirement_id')}: unresolved source evidence IDs {sorted(missing_ids)}")
        revision_evidence = evidence_by_id.get("EVD-SOURCE-REVISION")
        source = report.get("source", {})
        if not revision_evidence or revision_evidence.get("commit_sha") != source.get("commit_sha") or revision_evidence.get("tree_sha") != source.get("tree_sha"):
            errors.append("source revision evidence does not bind to the report commit/tree SHA")
        if report.get("analysis", {}).get("analysis_boundary", {}).get("level") != "STRUCTURAL_INVENTORY_ONLY":
            errors.append("read-only runner must disclose its structural-inventory analysis boundary")
    return errors

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--report")
    args=parser.parse_args()
    try:
        errors=validate(args.report)
    except Exception as exc:
        print("FAIL:",exc)
        raise SystemExit(1) from exc
    if errors:
        for error in errors: print("FAIL:",error)
        raise SystemExit(1)
    print("PASS: nine typed contracts, valid/invalid fixtures, twelve OHPI oracle profiles, authority boundaries and legacy 27-field compatibility.")
