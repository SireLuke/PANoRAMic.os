#!/usr/bin/env python3
"""Read-only inventory of the GitHub Actions checks defined in .github/workflows.

Purpose (issue #242): "maintain a versioned inventory of effective required checks; missing evidence is
unknown, never green". This script reports what the workflow files *define*. It does NOT read GitHub
settings or rulesets, so it cannot say which checks are *required*; reconcile against settings separately.

Usage: python3 experiments/ci_inventory/ci_inventory.py [--json OUT.json] [--md OUT.md]
"""
import argparse, collections, json, pathlib
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
WF = ROOT / ".github" / "workflows"


def trig(on):
    """Normalise the `on:` block to {event: config}."""
    if isinstance(on, str): return {on: {}}
    if isinstance(on, list): return {e: {} for e in on}
    return {k: (v or {}) for k, v in (on or {}).items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json"); ap.add_argument("--md")
    a = ap.parse_args()
    rows = []; jobs_all = []
    for p in sorted(WF.glob("*.y*ml")):
        d = yaml.safe_load(p.read_text(encoding="utf-8"))
        on = trig(d.get(True, d.get("on")))          # PyYAML (YAML 1.1) parses the key `on` as True
        pr = on.get("pull_request") or on.get("pull_request_target")
        pu = on.get("push")
        wf = dict(
            file=p.name, name=d.get("name", p.stem),
            events=sorted(on),
            pr_runs=("pull_request" in on) or ("pull_request_target" in on),
            pr_branches=(pr or {}).get("branches"), pr_paths=(pr or {}).get("paths"),
            push_branches=(pu or {}).get("branches") if pu is not None else None,
            push_paths=(pu or {}).get("paths") if pu is not None else None,
            runs_on_push_to_main=(pu is not None and (pu.get("branches") is None or "main" in pu.get("branches", []))),
            concurrency=d.get("concurrency"),
            schedule=bool(on.get("schedule")),
        )
        wf["jobs"] = []
        for jid, j in (d.get("jobs") or {}).items():
            job = dict(id=jid, display=j.get("name", jid), workflow=wf["name"], file=p.name,
                       cond=j.get("if"), continue_on_error=j.get("continue-on-error", False),
                       needs=j.get("needs"), timeout=j.get("timeout-minutes"),
                       matrix=bool((j.get("strategy") or {}).get("matrix")))
            wf["jobs"].append(job); jobs_all.append(job)
        rows.append(wf)
    names = collections.Counter(j["display"] for j in jobs_all)
    out = dict(workflows=rows, summary=dict(
        workflow_files=len(rows), jobs=len(jobs_all),
        pr_triggered=sum(w["pr_runs"] for w in rows),
        pr_path_filtered=sum(bool(w["pr_runs"] and w["pr_paths"]) for w in rows),
        pr_always=sum(bool(w["pr_runs"] and not w["pr_paths"]) for w in rows),
        never_on_pr=[w["file"] for w in rows if not w["pr_runs"]],
        runs_on_push_to_main=[w["file"] for w in rows if w["runs_on_push_to_main"]],
        pr_but_not_push_main=[w["file"] for w in rows if w["pr_runs"] and not w["runs_on_push_to_main"]],
        duplicate_job_display_names={n: c for n, c in names.items() if c > 1},
        jobs_continue_on_error=[f'{j["file"]}:{j["id"]}' for j in jobs_all if j["continue_on_error"]],
        jobs_with_if=[f'{j["file"]}:{j["id"]}' for j in jobs_all if j["cond"]],
        workflows_with_concurrency=[w["file"] for w in rows if w["concurrency"]],
        workflows_cancel_in_progress=[w["file"] for w in rows if isinstance(w["concurrency"], dict)
                                      and w["concurrency"].get("cancel-in-progress")],
    ))
    if a.json: pathlib.Path(a.json).write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    md = ["| workflow file | jobs (check names) | on PR | path-filtered | post-merge on main |", "|---|---|---|---|---|"]
    for w in rows:
        md.append(f'| `{w["file"]}` | {", ".join("`"+j["display"]+"`" for j in w["jobs"])} | '
                  f'{"yes" if w["pr_runs"] else "NO"} | {"yes" if (w["pr_runs"] and w["pr_paths"]) else ("no" if w["pr_runs"] else "-")} | '
                  f'{"yes" if w["runs_on_push_to_main"] else "NO"} |')
    if a.md: pathlib.Path(a.md).write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps(out["summary"], indent=1, default=str))
    if not (a.json or a.md): print("\n".join(md))


if __name__ == "__main__":
    main()
