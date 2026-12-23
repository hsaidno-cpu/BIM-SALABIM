# SPDX-License-Identifier: Apache-2.0
"""Read-only Stage-I repository inspection and BSO-00 reference routing."""
from __future__ import annotations
import argparse, hashlib, json, os, re, stat, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

PRIMARY={"OHPI-SD-01","OHPI-SD-03","OHPI-SD-04","OHPI-SD-05","OHPI-SD-07"}
GUARDS={"OHPI-SD-02","OHPI-SD-09"}
MAP="plugins/bim-salabim-sysdev/references/open-horizon-intelligence/domain-map.json"
SKILL_PATHS={
 "BSO-00":"plugins/bim-salabim-sysdev/skills/bim-master-orchestrator/SKILL.md",
 "SRC-01":"plugins/bim-salabim-sysdev/skills/source-intelligence-aut01/SKILL.md",
 "ENG-02":"plugins/bim-salabim-sysdev/skills/engineering-foundation-aut02/SKILL.md",
 "CTR-03":"plugins/bim-salabim-sysdev/skills/integration-contract-aut03/SKILL.md",
 "REQ-04":"plugins/bim-salabim-sysdev/skills/requirement-task-intelligence/SKILL.md",
 "SYSDEV-05":"plugins/bim-salabim-sysdev/skills/software-systems-development/SKILL.md",
 "FLO-06":"plugins/bim-salabim-sysdev/skills/floss-reuse-intelligence/SKILL.md",
 "EXE-07":"plugins/bim-salabim-sysdev/skills/bounded-engineering-execution/SKILL.md",
 "VER-08":"plugins/bim-salabim-sysdev/skills/verification-evidence-assurance/SKILL.md",
 "SYN-09":"plugins/bim-salabim-sysdev/skills/knowledge-reconciliation/SKILL.md",
 "AEDC-01":"plugins/bim-salabim-sysdev/skills/autonomous-engineering-decision/SKILL.md",
 "MREP-07":"plugins/bim-salabim-sysdev/skills/merger-readiness-engineering/SKILL.md"
}

def digest(data): return "sha256:"+hashlib.sha256(data).hexdigest()

def git(repo,*args,allow_failure=False):
    env=os.environ.copy()
    for key in ("GIT_DIR","GIT_WORK_TREE","GIT_INDEX_FILE","GIT_OBJECT_DIRECTORY","GIT_ALTERNATE_OBJECT_DIRECTORIES","GIT_COMMON_DIR","GIT_CONFIG_PARAMETERS","GIT_CONFIG_COUNT"):
        env.pop(key,None)
    for key in list(env):
        if key.startswith("GIT_CONFIG_KEY_") or key.startswith("GIT_CONFIG_VALUE_"):
            env.pop(key,None)
    env.update({"GIT_OPTIONAL_LOCKS":"0","GIT_CONFIG_NOSYSTEM":"1","GIT_CONFIG_GLOBAL":os.devnull,"GIT_TERMINAL_PROMPT":"0","GIT_NO_REPLACE_OBJECTS":"1","GIT_NO_LAZY_FETCH":"1"})
    result=subprocess.run(["git","-C",str(repo),"--no-optional-locks","-c","core.fsmonitor=false","-c","core.untrackedCache=false",*args],stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env,check=False)
    if result.returncode and not allow_failure:
        raise RuntimeError(result.stderr.decode("utf-8","replace").strip())
    return result.stdout

def worktree_digest(repo):
    records=[]
    for current,dirs,names in os.walk(repo,followlinks=False):
        current=Path(current); keep=[]
        for name in sorted(dirs):
            path=current/name
            st=path.lstat()
            if stat.S_ISLNK(st.st_mode):
                records.append({"path":path.relative_to(repo).as_posix(),"kind":"symlink_dir","target":os.readlink(path),"mode":stat.S_IMODE(st.st_mode)})
            else: keep.append(name)
        dirs[:]=keep
        for name in sorted(names):
            path=current/name; st=path.lstat()
            if stat.S_ISLNK(st.st_mode):
                records.append({"path":path.relative_to(repo).as_posix(),"kind":"symlink","target":os.readlink(path),"mode":stat.S_IMODE(st.st_mode)})
            elif stat.S_ISREG(st.st_mode):
                data=path.read_bytes()
                records.append({"path":path.relative_to(repo).as_posix(),"kind":"file","mode":stat.S_IMODE(st.st_mode),"size":len(data),"sha256":hashlib.sha256(data).hexdigest()})
            else:
                records.append({"path":path.relative_to(repo).as_posix(),"kind":"special","mode":stat.S_IMODE(st.st_mode),"size":st.st_size})
    payload=json.dumps(sorted(records,key=lambda x:x["path"]),sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
    return digest(payload)

def snapshot(repo):
    # Read every active config scope. git() isolates system/global config;
    # --show-scope includes config.worktree for linked worktrees.
    active_config=git(repo,"config","--null","--show-origin","--show-scope","--list")
    config_fields=active_config.split(b"\0")
    if not config_fields or config_fields[-1]!=b"" or (len(config_fields)-1)%3:
        raise RuntimeError("active Git configuration could not be parsed safely; read-only inspection fails closed")
    filter_entries=[]
    for index in range(0,len(config_fields)-1,3):
        scope,origin,key_value=config_fields[index:index+3]
        key=key_value.partition(b"\n")[0].decode("utf-8","replace").lower()
        if key.startswith("filter.") and key.rsplit(".",1)[-1] in {"clean","process","smudge"}:
            filter_entries.append(f"{scope.decode('utf-8','replace')}:{origin.decode('utf-8','replace')}:{key}")
    if filter_entries:
        raise RuntimeError("executable Git clean/process/smudge filters are configured in active repository/worktree scopes; read-only inspection refuses to invoke them: "+"; ".join(filter_entries))
    worktree_root=Path(git(repo,"rev-parse","--show-toplevel").decode().strip()).resolve()
    head=git(repo,"rev-parse","--verify","HEAD").decode().strip()
    tree=git(repo,"rev-parse","--verify",f"{head}^{{tree}}").decode().strip()
    branch=git(repo,"symbolic-ref","--short","-q","HEAD",allow_failure=True).decode().strip() or None
    status=git(repo,"status","--porcelain=v1","--untracked-files=all","-z")
    index=git(repo,"ls-files","--stage","-z")
    refs=git(repo,"for-each-ref","--format=%(refname) %(objectname)","refs/heads","refs/tags","refs/remotes")
    index_name=git(repo,"rev-parse","--git-path","index").decode().strip()
    index_path=Path(index_name)
    if not index_path.is_absolute(): index_path=(repo/index_path).resolve()
    git_dir=Path(git(repo,"rev-parse","--absolute-git-dir").decode().strip()).resolve()
    common_raw=git(repo,"rev-parse","--git-common-dir").decode().strip()
    common_dir=Path(common_raw)
    if not common_dir.is_absolute():
        common_dir=(repo/common_dir).resolve()
    admin_paths=sorted({git_dir,common_dir},key=lambda item:str(item))
    admin_rows=[{"path":str(item),"manifest_digest":worktree_digest(item)} for item in admin_paths]
    admin_digest=digest(json.dumps(admin_rows,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode())
    return {"head_sha":head,"tree_sha":tree,"branch":branch,"status_digest":digest(status),"status_clean":not bool(status),
            "index_entries_digest":digest(index),"refs_digest":digest(refs),
            "index_digest":digest(index_path.read_bytes()) if index_path.is_file() else None,
            "worktree_root":str(worktree_root),"git_dir":str(git_dir),"git_common_dir":str(common_dir),
            "worktree_manifest_digest":worktree_digest(worktree_root),"git_admin_manifest_digest":admin_digest}

def objects_at_tree(repo,tree_sha):
    objects={}
    for row in git(repo,"ls-tree","-r","-z","--full-tree",tree_sha).split(b"\0"):
        if not row: continue
        metadata,path=row.split(b"\t",1)
        mode,kind,oid=metadata.decode().split(" ",2)
        if kind=="blob": objects[os.fsdecode(path)]={"mode":mode,"sha":oid}
    return objects

def blob(repo,oid): return git(repo,"cat-file","blob",oid)

def safe_repo_id(value):
    value=(value or "UNKNOWN/UNKNOWN").strip()
    if value.startswith("https://github.com/"): value=value[len("https://github.com/"):].removesuffix(".git")
    if value.startswith("git@github.com:"): value=value[len("git@github.com:"):].removesuffix(".git")
    return value if re.fullmatch(r"[^/\s]+/[^/\s]+",value) else "UNKNOWN/UNKNOWN"

def dependency_rows(path,data):
    text=data.decode("utf-8","replace")
    if path.endswith("package.json"):
        try: doc=json.loads(text)
        except Exception: return ["INVALID_JSON"]
        return [f"{k}@{v}" for group in ("dependencies","devDependencies","optionalDependencies","peerDependencies") for k,v in sorted((doc.get(group) or {}).items())]
    if path.endswith(("requirements.txt","requirements-dev.txt")):
        return [x.strip() for x in text.splitlines() if x.strip() and not x.lstrip().startswith("#")]
    if path.endswith(("pyproject.toml","Cargo.toml")):
        try:
            import tomllib
            doc=tomllib.loads(text)
        except Exception: return ["UNPARSED_TOML"]
        if path.endswith("pyproject.toml"):
            project=doc.get("project") or {}; values=list(project.get("dependencies") or [])
            for group in (project.get("optional-dependencies") or {}).values(): values.extend(group)
            return sorted(str(x) for x in values)
        return [f"{k}={v}" for group in ("dependencies","dev-dependencies","build-dependencies") for k,v in sorted((doc.get(group) or {}).items())]
    if path.endswith("go.mod"):
        return [x.strip() for x in text.splitlines() if x.strip() and not x.lstrip().startswith("//")]
    return []

def analyse(repo,repository,instruction,requirements):
    before=snapshot(repo)
    if not before["status_clean"]:
        raise RuntimeError("dirty/untracked checkout; Stage-I fails closed and preserves it")
    objects=objects_at_tree(repo,before["tree_sha"])
    if MAP not in objects: raise RuntimeError("OHPI domain map absent at inspected revision")
    domain_map=json.loads(blob(repo,objects[MAP]["sha"]).decode())
    stage=next((x for x in domain_map.get("sequencing_baseline",{}).get("stages",[]) if x.get("id")=="stage_1"),None)
    if stage is None: raise RuntimeError("Stage-I sequencing contract missing")
    primary=set(stage.get("primary_domains",[])); guards=set(stage.get("guardrail_domains",[]))
    if primary!=PRIMARY or guards!=GUARDS: raise RuntimeError("Stage-I domain route differs from adopted baseline")
    domains={x.get("id"):x for x in domain_map.get("domains",[])}
    if set(domains)!={f"OHPI-SD-{i:02d}" for i in range(1,13)}: raise RuntimeError("OHPI map must contain exactly twelve unique IDs")
    if domain_map.get("routing_owner")!="BSO-00" or domain_map.get("capability_registry_owner")!="HSAR": raise RuntimeError("router/registry ownership mismatch")
    selected=sorted(primary|guards); skills=[]
    for did in selected:
        family_ids=domains[did].get("skill_families")
        if not isinstance(family_ids,list) or not family_ids:
            raise RuntimeError(f"{did} has no declared skill-family mapping")
        for skill in family_ids:
            skill_path=SKILL_PATHS.get(skill)
            if not skill_path or skill_path not in objects:
                raise RuntimeError(f"{did} maps to unknown or unavailable active skill family: {skill}")
            if skill not in skills: skills.append(skill)
    paths=sorted(objects); top=sorted({p.split("/",1)[0] for p in paths}); dirs={}
    for path in paths:
        parts=path.split("/")
        for n in range(1,len(parts)):
            key="/".join(parts[:n]); dirs[key]=dirs.get(key,0)+1
    manifests=[]; dependencies=[]
    for path in paths:
        if Path(path).name in ("requirements.txt","requirements-dev.txt") or path.endswith(("plugin.json","package.json","pyproject.toml","Cargo.toml","go.mod","openai.yaml")):
            data=blob(repo,objects[path]["sha"]); identity="UNKNOWN"; version=None
            if path.endswith(".json"):
                try:
                    item=json.loads(data.decode()); identity=item.get("name","UNKNOWN"); version=item.get("version")
                except Exception: identity="INVALID_JSON"
            elif path.endswith("openai.yaml"):
                match=re.search(r"(?m)^name:\s*(.+)$",data.decode("utf-8","replace"))
                if match: identity=match.group(1).strip()
            manifests.append({"path":path,"kind":Path(path).name,"identity":identity,"version":version})
            rows=dependency_rows(path,data)
            if rows: dependencies.append({"manifest_path":path,"ecosystem":Path(path).name,"dependencies":rows})
    source_evidence_id="EVD-SOURCE-REVISION"
    evidence=[{"evidence_id":source_evidence_id,"path":"git-tree","git_blob_sha":None,
               "content_digest":digest((before["head_sha"]+"\n"+before["tree_sha"]).encode()),
               "commit_sha":before["head_sha"],"tree_sha":before["tree_sha"]}]
    evidence_paths=("README.md","plugins/bim-salabim-sysdev/README.md","plugins/bim-salabim-sysdev/plugin.json",
      "plugins/bim-salabim-sysdev/.codex-plugin/plugin.json","plugins/bim-salabim-sysdev/skills/bim-master-orchestrator/SKILL.md",MAP,
      "plugins/bim-salabim-sysdev/references/open-horizon-intelligence/stage-sequencing.md",
      "plugins/bim-salabim-sysdev/references/open-horizon-intelligence/acceptance-matrix.md",
      "tools/sysdev/contracts/contract-index.json","tools/sysdev/contracts/domain-oracle-matrix.json")
    for path in evidence_paths:
        if path in objects:
            data=blob(repo,objects[path]["sha"])
            evidence.append({"evidence_id":f"EVD-SRC-{len(evidence):04d}","path":path,
                             "git_blob_sha":objects[path]["sha"],"content_digest":digest(data)})
    now=datetime.now(timezone.utc)
    runid="SLICE-RO-"+before["head_sha"][:12].upper()+"-"+now.strftime("%H%M%S")
    req_rows=[{"requirement_id":f"REQ-RO-{i:02d}","statement":value,"domain_ids":selected,
                "source_evidence_ids":[source_evidence_id]} for i,value in enumerate(requirements,1)]
    report={
      "schema_version":"0.1.0","run_id":runid,"recorded_at":now.isoformat().replace("+00:00","Z"),
      "instruction":{"text":instruction,"digest":digest(instruction.encode())},
      "source":{"repository":repository,"ref":before["branch"] or "DETACHED_HEAD","branch":before["branch"],"commit_sha":before["head_sha"],"tree_sha":before["tree_sha"],"tracked_file_count":len(objects),"worktree_manifest_digest":before["worktree_manifest_digest"],"index_digest":before["index_digest"]},
      "route":{"router":"BSO-00","execution_kind":"REFERENCE_ROUTED_READ_ONLY","host_invocation":"NOT_VERIFIED","stage_id":"stage_1","primary_domains":sorted(primary),"guardrail_domains":sorted(guards),"skill_families":skills,"selection_rationale":"BSO-00 applies the Stage-I primary domains with SD-02/SD-09 guardrails and composes existing skill families only. Native host dispatch is not claimed."},
      "requirements":req_rows,
      "analysis":{"analysis_boundary":{"level":"STRUCTURAL_INVENTORY_ONLY",
          "architecture_alternatives":"NOT_ASSESSED","nonfunctional_requirements":"NOT_ASSESSED",
          "risk_assessment":"NOT_ASSESSED","semantic_requirement_to_file_trace":"NOT_ASSESSED",
          "disclosure":"This runner provides exact-source inventory and reference routing only; it does not claim a complete architecture review or semantic requirements analysis."},
        "top_level_entries":top,"directory_inventory":dirs,"manifest_inventory":manifests,"dependency_inventory":dependencies,
        "domain_contract_inventory":{"domain_count":len(domains),"domain_ids":sorted(domains),"stage_contract_present":"plugins/bim-salabim-sysdev/references/open-horizon-intelligence/stage-sequencing.md" in objects},
        "test_inventory":{"test_file_count":sum(1 for p in paths if p.startswith("tests/") and p.endswith((".py",".json"))),"workflow_count":sum(1 for p in paths if p.startswith(".github/workflows/") and p.endswith((".yml",".yaml"))),"executed_tests":False},
        "evidence_pointers":evidence},
      "work_package":{"objective":"Produce source-bound engineering analysis without repository mutation.","included":["repository structure and manifests","dependency declarations","OHPI Stage-I route","requirements and evidence plan"],"excluded":["file writes","dependency installation","target build/test","branch/commit/PR","remote/secret/deployment changes"],"deliverables":["source manifest","dependency inventory","domain/skill route","bounded work package and evidence plan"],"stop_conditions":["dirty checkout","missing exact HEAD/tree","invalid OHPI route","source access gap","pre/post fingerprint mismatch"],"acceptance_criteria":["exact commit/tree captured","Stage-I route matches contract","repository state identical before/after"]},
      "verification":{"oracles":[{"domain_id":did,"oracle":domains[did]["oracle"]} for did in selected],"evidence_plan":["exact HEAD/tree","Git object inventory","refs/index digest","worktree manifest digest","before/after comparison","blob SHA/content digest"]},
      "execution":{"mode":"READ_ONLY","git_commands":["rev-parse","symbolic-ref","status","ls-files","for-each-ref","ls-tree","cat-file blob","rev-parse --git-path index"],"mutation_commands_invoked":False,"side_effects_attempted":False,"repository_unchanged":False,"state_before":before,"state_after":{}},
      "limitations":["Reference-routed BSO-00 behavior is exercised; native plugin-host invocation is NOT_VERIFIED.",
        "This is structural source inventory and route evidence, not a complete architecture alternative analysis.",
        "Non-functional requirement derivation, semantic requirement-to-file mapping and risk assessment are NOT_ASSESSED.",
        "No target build/test or operational action is executed.",
        "Dependency inventory reflects declarations in recognized manifests, not a fully resolved transitive graph.",
        "Independent technical acceptance remains separate."]
    }
    after=snapshot(repo); unchanged=before==after
    report["execution"]["state_after"]=after; report["execution"]["repository_unchanged"]=unchanged
    if not unchanged:
        report["execution"]["side_effects_attempted"]=True
        report["limitations"].append("Repository fingerprint changed during analysis; result is FAIL.")
    return report

def protected_repository_paths(repo):
    root=Path(git(repo,"rev-parse","--show-toplevel").decode().strip()).resolve()
    git_dir=Path(git(repo,"rev-parse","--absolute-git-dir").decode().strip()).resolve()
    common_raw=git(repo,"rev-parse","--git-common-dir").decode().strip()
    common=Path(common_raw)
    if not common.is_absolute(): common=(root/common).resolve()
    return tuple(sorted({root,git_dir,common},key=lambda item:str(item)))

def safe_output_path(repo,requested):
    output=requested.expanduser().resolve(strict=False)
    for protected in protected_repository_paths(repo):
        if output==protected or protected in output.parents:
            raise RuntimeError(f"report output is inside a protected repository/Git directory: {protected}")
    if output.exists():
        raise RuntimeError("report output already exists; exclusive creation refuses overwrite or hardlink aliases")
    if not output.parent.is_dir():
        raise RuntimeError("report output parent must already exist outside the protected repository")
    return output

def write_report_exclusive(output,payload):
    flags=os.O_WRONLY|os.O_CREAT|os.O_EXCL
    if hasattr(os,"O_NOFOLLOW"): flags|=os.O_NOFOLLOW
    fd=os.open(str(output),flags,0o600)
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
    except Exception:
        try: output.unlink()
        except FileNotFoundError: pass
        raise

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",type=Path,required=True); parser.add_argument("--repository-id")
    parser.add_argument("--instruction",required=True); parser.add_argument("--requirement",action="append",default=[]); parser.add_argument("--output",type=Path)
    args=parser.parse_args(); repo=args.repo.expanduser().resolve(strict=True)
    if not repo.is_dir(): parser.error("--repo must resolve to a directory")
    try:
        output=safe_output_path(repo,args.output) if args.output else None
        requirements=args.requirement or ["Identify the exact source revision and repository structure.","Select Stage-I domains and prepare a bounded inventory plan.","Prove the repository is unchanged before and after analysis."]
        result=analyse(repo,safe_repo_id(args.repository_id),args.instruction,requirements)
        payload=json.dumps(result,indent=2,ensure_ascii=False)+"\n"
        if output:
            write_report_exclusive(output,payload)
            print(json.dumps({"run_id":result["run_id"],"commit_sha":result["source"]["commit_sha"],"repository_unchanged":result["execution"]["repository_unchanged"],"report_path":str(output),"host_invocation":result["route"]["host_invocation"]}))
        else: print(payload,end="")
        return 0 if result["execution"]["repository_unchanged"] else 3
    except Exception as exc:
        print("READ_ONLY_SLICE_BLOCKED: "+str(exc),file=sys.stderr); return 2

if __name__=="__main__": raise SystemExit(main())
