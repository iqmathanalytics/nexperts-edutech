#!/usr/bin/env python3
"""Phase 2: US-localize leftover MY body copy in HTML + course batches; restore USD salary bands."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from apply_us_rebrand import SALARY_MAP  # noqa: E402
from site_config import MY_ONLY_FILES, us_localize_text  # noqa: E402

REMOTE = "academy-upstream/main"


def git_show(rel: str) -> str | None:
    try:
        out = subprocess.check_output(
            ["git", "show", f"{REMOTE}:{rel.replace(chr(92), '/')}"],
            cwd=ROOT,
            stderr=subprocess.DEVNULL,
        )
        return out.decode("utf-8", errors="replace")
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def restore_salary_bands(cur: str, academy: str | None) -> str:
    """Replace placeholder salary strong-tags using Academy RM lines → SALARY_MAP."""
    if not academy:
        return cur
    for m in re.finditer(
        r"(Expected salary range after )([^:]+)(:\s*<strong[^>]*>)(RM [^<]+)(</strong>)",
        academy,
    ):
        after = m.group(2)
        rm_text = m.group(4)
        usd = None
        for rm, mapped in SALARY_MAP:
            if rm == rm_text or rm in rm_text:
                usd = mapped
                break
        if not usd:
            continue
        pat = re.compile(
            rf"(Expected salary range after {re.escape(after)}:\s*<strong[^>]*>)([^<]*)(</strong>)"
        )
        cur, _n = pat.subn(rf"\g<1>{usd}\3", cur, count=1)
    return cur


def should_skip(rel: str) -> bool:
    if rel in MY_ONLY_FILES:
        return True
    if rel.startswith("admin/") or rel.startswith("docs/"):
        return False
    return False


def process_text(rel: str, text: str) -> str:
    academy = git_show(rel)
    out = us_localize_text(text)
    out = restore_salary_bands(out, academy)
    # Drop MY employer framing leftovers after salary
    out = out.replace(" in US government and large enterprises.", " in the US market.")
    out = out.replace(" in US enterprises and banks.", " in the US market.")
    out = out.replace(" in US enterprises and tech firms.", " in the US market.")
    out = out.replace(" in US enterprises and consulting firms.", " in the US market.")
    out = out.replace(" in US enterprises and service providers.", " in the US market.")
    out = out.replace(" in US enterprises.", " in the US market.")
    return out


def main() -> int:
    targets: list[Path] = []
    targets.extend(ROOT.glob("courses/*.html"))
    targets.extend(ROOT.glob("_course_batch_*.py"))
    for name in (
        "index.html",
        "ceh.html",
        "ccna.html",
        "python-bootcamp.html",
        "data-science-with-python.html",
        "contact.html",
        "about.html",
        "privacy-policy.html",
    ):
        p = ROOT / name
        if p.exists():
            targets.append(p)
    # catalog / legacy builders may embed copy
    for p in ROOT.glob("scripts/build_*.py"):
        targets.append(p)

    n = 0
    for path in sorted(set(targets)):
        rel = path.relative_to(ROOT).as_posix()
        if should_skip(rel):
            continue
        if path.suffix.lower() not in {".html", ".py"}:
            continue
        cur = path.read_text(encoding="utf-8", errors="replace")
        new = process_text(rel, cur)
        if new != cur:
            path.write_text(new, encoding="utf-8", newline="\n")
            n += 1
            print(rel)
    print(f"updated {n} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
