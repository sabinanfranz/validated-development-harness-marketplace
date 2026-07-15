#!/usr/bin/env python3
"""Dependency-free static package checks for this marketplace repository.

These checks reject malformed packages and fixtures. They do not claim that an
LLM routed or executed a prompt correctly; forward-test evidence is a separate
release gate in tests/release-checklist.md.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "validated-development-harness"
SKILLS = PLUGIN / "skills"
EXPECTED_SKILLS = {"validated-plan", "development-harness"}
EXPECTED_LEVELS = {0, 1, 2, 3}
EXPECTED_AXES = {f"R{number}" for number in range(1, 7)}
FORBIDDEN_PATTERNS = {
    "external harness state": re.compile(r"\.omc(?:/|\\b)", re.IGNORECASE),
    "external harness name": re.compile(r"oh-my|ralph", re.IGNORECASE),
    "missing companion skill": re.compile(r"validated-plan-only", re.IGNORECASE),
    "vendor model": re.compile(r"\b(?:opus|sonnet|haiku|claude|anthropic|gemini)\b", re.IGNORECASE),
    "local user path": re.compile(r"/Users/[^/\s]+/"),
    "commit history assumption": re.compile(r"HEAD~1"),
    "protected default artifact path": re.compile(r"\.codex/plans"),
    "empty-directory collision loophole": re.compile(
        r"(?:any|suffix any) non-empty candidate|reuse a non-empty run directory",
        re.IGNORECASE,
    ),
    "resume promotion loophole": re.compile(
        r"changing a resumed underlying operation from `plan_only` to `execute`",
        re.IGNORECASE,
    ),
}
REQUIRED_CONTRACT_ANCHORS = {
    "validated-plan/references/workflow.md": (
        "planning-runs/{slug}",
        "Two-Phase Product Writes",
        "review-result.md",
        "run_mode",
        "SHA-256",
        "write_baseline",
        "goal-sha256",
        "reparse point",
        "artifact_container",
        "zero byte after every source",
        "stored_run_mode",
        "any existing candidate path",
        "Do not invoke Python, Node.js",
        "without creating or changing any run artifact",
    ),
    "validated-plan/references/templates.md": (
        "Required Output Schema",
        "resume_instruction",
        "stored_run_mode",
    ),
    "development-harness/references/rulebook-v2.md": (
        "planning-runs/{slug}",
        "Workspace Safety At Every Level",
        "completion_owner",
        "Reserve the chosen path only in memory",
        "reparse point",
        "artifact containers",
        "stored_run_mode",
        "including an empty directory",
        "For a new Level 2 run",
        "completion_owner` other than `development-harness",
        "Do not invoke Python, Node.js",
    ),
}


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def text_files(directory: Path):
    for path in directory.rglob("*"):
        if path.is_file() and path.suffix.lower() in {".md", ".yaml", ".yml", ".json"}:
            yield path


def referenced_markdown_paths(markdown: str) -> set[str]:
    """Return skill-local reference paths from inline code and Markdown links."""
    inline = re.findall(r"`(references/[A-Za-z0-9._/-]+\.md)`", markdown)
    links = re.findall(r"\]\((references/[A-Za-z0-9._/-]+\.md)\)", markdown)
    return set(inline + links)


def expected_level_from_fixture(case: dict[str, object]) -> int | None:
    """Evaluate fixture data against the published score/floor contract."""
    axes = case.get("expected_axes")
    if not isinstance(axes, dict) or set(axes) != EXPECTED_AXES:
        return None
    if any(value not in {0, 1} for value in axes.values()):
        return None
    score = sum(int(value) for value in axes.values())
    base = 0 if score == 0 else 1 if score <= 2 else 2 if score <= 4 else 3
    floor = 2 if axes["R4"] or axes["R5"] else 0
    if case.get("forced_by") in {"contract_change", "macro_plan_change", "user_behavior_change"}:
        floor = max(floor, 2)
    if case.get("forced_by") in {"whole_wave", "complex_work", "upper_plan_failure"}:
        floor = 3
    return max(base, floor)


def main() -> int:
    errors: list[str] = []

    manifest_path = PLUGIN / ".codex-plugin" / "plugin.json"
    try:
        manifest = json.loads(manifest_path.read_text())
    except Exception as exc:  # noqa: BLE001
        fail(errors, f"manifest parse failed: {exc}")
        manifest = {}

    if manifest.get("name") != PLUGIN.name:
        fail(errors, "plugin folder and manifest name differ")
    if manifest.get("skills") != "./skills/":
        fail(errors, "manifest skills path must be ./skills/")
    if not re.fullmatch(
        r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?",
        str(manifest.get("version", "")),
    ):
        fail(errors, "plugin version is not semver-like")

    marketplace_path = ROOT / ".agents" / "plugins" / "marketplace.json"
    try:
        marketplace = json.loads(marketplace_path.read_text())
        entries = marketplace.get("plugins", [])
        if marketplace.get("name") != "validated-harnesses":
            fail(errors, "marketplace name must be validated-harnesses")
        if not isinstance(entries, list) or len(entries) != 1:
            fail(errors, "marketplace must contain exactly one plugin entry")
        else:
            entry = entries[0]
            source = entry.get("source", {})
            if entry.get("name") != PLUGIN.name:
                fail(errors, "marketplace entry name differs from plugin name")
            if source.get("source") != "local" or source.get("path") != "./plugins/validated-development-harness":
                fail(errors, "marketplace local source does not resolve to the canonical plugin")
    except Exception as exc:  # noqa: BLE001
        fail(errors, f"marketplace parse failed: {exc}")

    actual_skills = {path.name for path in SKILLS.iterdir() if path.is_dir()}
    if actual_skills != EXPECTED_SKILLS:
        fail(errors, f"expected exactly {sorted(EXPECTED_SKILLS)}, found {sorted(actual_skills)}")

    for name in sorted(EXPECTED_SKILLS):
        skill = SKILLS / name
        skill_md = skill / "SKILL.md"
        if not skill_md.exists():
            fail(errors, f"{name}: missing SKILL.md")
            continue
        lines = skill_md.read_text().splitlines()
        if len(lines) >= 500:
            fail(errors, f"{name}: SKILL.md has {len(lines)} lines; must be under 500")

        for reference in (skill / "references").glob("*.md"):
            ref_lines = reference.read_text().splitlines()
            if len(ref_lines) > 100:
                preview = "\n".join(ref_lines[:40]).lower()
                if (
                    "## table of contents" not in preview
                    and "## contents" not in preview
                    and "## 목차" not in preview
                ):
                    fail(errors, f"{reference.relative_to(ROOT)}: long reference lacks a table of contents")

        markdown = skill_md.read_text()
        for rel in sorted(referenced_markdown_paths(markdown)):
            target = skill / rel
            if not target.exists():
                fail(errors, f"{name}: missing referenced file {rel}")
            elif skill.resolve() not in target.resolve().parents:
                fail(errors, f"{name}: reference escapes skill directory: {rel}")

    for path in text_files(SKILLS):
        content = path.read_text(errors="replace")
        for label, pattern in FORBIDDEN_PATTERNS.items():
            if pattern.search(content):
                fail(errors, f"{path.relative_to(ROOT)}: forbidden {label}")

    for rel, anchors in REQUIRED_CONTRACT_ANCHORS.items():
        contract = SKILLS / rel
        if not contract.exists():
            fail(errors, f"missing contract file {contract.relative_to(ROOT)}")
            continue
        content = contract.read_text()
        for anchor in anchors:
            if anchor not in content:
                fail(errors, f"{contract.relative_to(ROOT)}: missing contract anchor {anchor!r}")

    fixtures: dict[str, list[dict[str, object]]] = {}
    for fixture in (ROOT / "tests" / "fixtures").glob("*.json"):
        try:
            value = json.loads(fixture.read_text())
            if not isinstance(value, list) or not value:
                fail(errors, f"{fixture.relative_to(ROOT)}: fixture must be a non-empty list")
                continue
            if not all(isinstance(item, dict) for item in value):
                fail(errors, f"{fixture.relative_to(ROOT)}: every fixture entry must be an object")
                continue
            ids = [item.get("id") for item in value]
            if not all(isinstance(item_id, str) and item_id for item_id in ids):
                fail(errors, f"{fixture.relative_to(ROOT)}: every fixture needs a non-empty id")
            if len(ids) != len(set(ids)):
                fail(errors, f"{fixture.relative_to(ROOT)}: fixture ids must be unique")
            fixtures[fixture.name] = value
        except Exception as exc:  # noqa: BLE001
            fail(errors, f"{fixture.relative_to(ROOT)}: JSON parse failed: {exc}")

    routing = fixtures.get("routing-cases.json", [])
    valid_skills = EXPECTED_SKILLS | {None}
    valid_modes = {"plan_only", "execute", "resume"}
    for case in routing:
        if not isinstance(case.get("prompt"), str) or not case.get("prompt"):
            fail(errors, f"routing case {case.get('id')}: prompt must be non-empty")
        if case.get("expected_skill") not in valid_skills:
            fail(errors, f"routing case {case.get('id')}: invalid expected_skill")
        if "expected_mode" in case and case.get("expected_mode") not in valid_modes:
            fail(errors, f"routing case {case.get('id')}: invalid expected_mode")
    routing_ids = {str(case.get("id")) for case in routing}
    for required_fragment in ("negative", "explicit", "implicit", "-ko", "-en"):
        if not any(required_fragment in case_id for case_id in routing_ids):
            fail(errors, f"routing fixtures lack {required_fragment} coverage")
    positive_routing = [case for case in routing if case.get("expected_skill") is not None]
    negative_routing = [case for case in routing if case.get("expected_skill") is None]
    if len(positive_routing) != 5 or len(negative_routing) != 3:
        fail(errors, "public-submission routing fixtures must contain exactly 5 positive and 3 negative cases")

    levels = fixtures.get("level-cases.json", [])
    actual_levels = {case.get("expected_level") for case in levels}
    if actual_levels != EXPECTED_LEVELS:
        fail(errors, f"level fixtures must cover exactly {sorted(EXPECTED_LEVELS)}")
    for case in levels:
        if not isinstance(case.get("task"), str) or not case.get("task"):
            fail(errors, f"level case {case.get('id')}: task must be non-empty")
        calculated = expected_level_from_fixture(case)
        if calculated is None:
            fail(errors, f"level case {case.get('id')}: expected_axes must define R1-R6 as 0 or 1")
        elif calculated != case.get("expected_level"):
            fail(
                errors,
                f"level case {case.get('id')}: expected_level {case.get('expected_level')} "
                f"conflicts with score/floor result {calculated}",
            )
        if case.get("expected_level") in {2, 3} and not case.get("forced_by"):
            fail(errors, f"level case {case.get('id')}: forced level needs forced_by evidence")

    if errors:
        print("STATIC PACKAGE CHECK FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("STATIC PACKAGE CHECK PASSED")
    print(f"plugin={manifest.get('name')} version={manifest.get('version')} skills={sorted(actual_skills)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
