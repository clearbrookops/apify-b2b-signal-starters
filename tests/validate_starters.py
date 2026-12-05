"""Offline QA validator for apify-starters n8n workflows, MCP configs, and Apify actor schemas."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

STARTERS_ROOT = Path(__file__).resolve().parent.parent
PROJECTS_ROOT = STARTERS_ROOT.parent

EXPECTED_KITS = {
    "1-ats-hiring-stack-alerts": (
        "clearbrookops~greenhouse-lever-ashby-jobs-scraper-tech-stack-diff",
        "clearbrookops/greenhouse-lever-ashby-jobs-scraper-tech-stack-diff",
    ),
    "2-saas-pricing-diff-alerts": (
        "clearbrookops~saas-pricing-plan-change-monitor",
        "clearbrookops/saas-pricing-plan-change-monitor",
    ),
    "3-biotech-nih-trials-lead-router": (
        "clearbrookops~nih-clinicaltrials-biotech-funding-monitor",
        "clearbrookops/nih-clinicaltrials-biotech-funding-monitor",
    ),
}

ACTOR_DIRS = [
    "apify-ats",
    "apify-pricing-diff",
    "apify-biotech-signals",
]

SECRET_PATTERNS = [
    re.compile(r"apify_api_[A-Za-z0-9]{10,}"),
    re.compile(r"https://hooks\.slack\.com/services/[A-Za-z0-9/_-]+"),
]


def validate_n8n_workflow(kit_dir: Path, expected_slug_tilde: str) -> list[str]:
    errors: list[str] = []
    wf_path = kit_dir / "n8n-workflow.json"
    if not wf_path.exists():
        return [f"Missing {wf_path}"]

    raw = wf_path.read_text(encoding="utf-8")
    for pat in SECRET_PATTERNS:
        if pat.search(raw):
            errors.append(f"{wf_path.name}: hardcoded secret/webhook detected")

    data = json.loads(raw)
    nodes = data.get("nodes") or []
    connections = data.get("connections") or {}
    if len(nodes) < 4:
        errors.append(f"{wf_path.name}: expected >= 4 nodes, found {len(nodes)}")

    node_names = set()
    node_ids = set()
    found_actor_url = False

    for node in nodes:
        nid = node.get("id")
        name = node.get("name")
        ntype = node.get("type", "")
        if not nid or nid in node_ids:
            errors.append(f"{wf_path.name}: missing or duplicate node id {nid!r}")
        node_ids.add(nid)
        if not name or name in node_names:
            errors.append(f"{wf_path.name}: missing or duplicate node name {name!r}")
        node_names.add(name)
        if not ntype.startswith("n8n-nodes-base."):
            errors.append(f"{wf_path.name}: non-core node type {ntype!r} in {name!r}")
        params = node.get("parameters") or {}
        url = params.get("url", "")
        if f"https://api.apify.com/v2/acts/{expected_slug_tilde}/run-sync-get-dataset-items" == url:
            found_actor_url = True
        json_body = params.get("jsonBody", "")
        if isinstance(json_body, str) and json_body.lstrip().startswith("{"):
            try:
                body_obj = json.loads(json_body)
            except json.JSONDecodeError as exc:
                errors.append(f"{wf_path.name}: invalid jsonBody in {name!r}: {exc}")
            else:
                if "targets" in body_obj:
                    targets = body_obj["targets"]
                    if not isinstance(targets, list) or not all(isinstance(t, str) for t in targets):
                        errors.append(f"{wf_path.name}: jsonBody targets in {name!r} must be list[str]")

    if not found_actor_url:
        errors.append(f"{wf_path.name}: missing exact Apify run-sync URL for {expected_slug_tilde}")

    if not connections:
        errors.append(f"{wf_path.name}: empty connections")

    for src_name, port_map in connections.items():
        if src_name not in node_names:
            errors.append(f"{wf_path.name}: connection source {src_name!r} not in nodes")
        for branch_list in (port_map or {}).get("main", []):
            for edge in branch_list:
                tgt = edge.get("node")
                if tgt not in node_names:
                    errors.append(f"{wf_path.name}: connection target {tgt!r} not in nodes")

    return errors


def validate_mcp_config(kit_dir: Path, expected_slug_slash: str) -> list[str]:
    errors: list[str] = []
    mcp_path = kit_dir / "mcp-config.json"
    if not mcp_path.exists():
        return [f"Missing {mcp_path}"]
    data = json.loads(mcp_path.read_text(encoding="utf-8"))
    servers = data.get("mcpServers") or {}
    if not servers:
        return [f"{mcp_path}: missing mcpServers"]
    expected_url = f"https://mcp.apify.com/?tools={expected_slug_slash}"
    if not any((v or {}).get("url") == expected_url for v in servers.values()):
        errors.append(f"{mcp_path}: expected server url {expected_url!r}")
    return errors


def validate_actor_configs(actor_name: str) -> list[str]:
    errors: list[str] = []
    actor_dir = PROJECTS_ROOT / actor_name / ".actor"
    actor_json = json.loads((actor_dir / "actor.json").read_text(encoding="utf-8"))
    input_json = json.loads((actor_dir / "input_schema.json").read_text(encoding="utf-8"))

    if actor_json.get("minMemoryMbytes") != 128 or actor_json.get("maxMemoryMbytes") != 512:
        errors.append(f"{actor_name}/actor.json: expected minMemoryMbytes=128 and maxMemoryMbytes=512")

    props = input_json.get("properties") or {}
    if not any("sectionCaption" in v for v in props.values()):
        errors.append(f"{actor_name}/input_schema.json: missing sectionCaption UI grouping")
    if input_json.get("required"):
        errors.append(f"{actor_name}/input_schema.json: required should be [] for zero-friction default runs")
    if actor_name in ("apify-ats", "apify-pricing-diff"):
        targets_prop = props.get("targets") or {}
        if targets_prop.get("editor") != "stringList":
            errors.append(f"{actor_name}/input_schema.json: targets.editor must be 'stringList'")
        defaults = targets_prop.get("default") or []
        if not defaults or not all(isinstance(x, str) for x in defaults):
            errors.append(f"{actor_name}/input_schema.json: targets.default must be non-empty list[str]")
    return errors


def main() -> int:
    all_errors: list[str] = []

    for kit_name, (tilde_slug, slash_slug) in EXPECTED_KITS.items():
        kit_dir = STARTERS_ROOT / kit_name
        if not (kit_dir / "README.md").exists():
            all_errors.append(f"Missing {kit_dir / 'README.md'}")
        all_errors.extend(validate_n8n_workflow(kit_dir, tilde_slug))
        all_errors.extend(validate_mcp_config(kit_dir, slash_slug))

    for actor_name in ACTOR_DIRS:
        all_errors.extend(validate_actor_configs(actor_name))

    if all_errors:
        print("VALIDATION FAILED:")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    print(
        f"ALL QA CHECKS PASS: {len(EXPECTED_KITS)} n8n workflows + "
        f"{len(EXPECTED_KITS)} MCP configs + {len(ACTOR_DIRS)} Apify actor schemas verified."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
