#!/usr/bin/env python3
"""Restore Academy RM list prices from git and bake static USD into batches + HTML.

USD = round_to_10(MYR * 0.24). Does not push Academy remotes.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REMOTE_REF = "academy-upstream/main"
RATE = 0.24

RM_AMOUNT = re.compile(r"RM\s*([\d,]+(?:\.\d+)?)", re.I)
PRICE_KW = re.compile(
    r"""(price(?:_orig)?\s*=\s*)(["'])(RM\s*[\d,]+(?:\.\d+)?)(\2)""",
    re.I,
)
ANY_PRICE_KW = re.compile(
    r"""(price(?:_orig)?\s*=\s*)(["'])([^"']*)(\2)""",
    re.I,
)
SCHEMA_CURRENCY = re.compile(r'("priceCurrency"\s*:\s*")MYR(")', re.I)
OFFER_BLOCK = re.compile(r'("offers"\s*:\s*\{)(.*?)(\n?\s*\})', re.S | re.I)


def round_to_10(n: float) -> int:
    return int(round(n / 10.0) * 10)


def parse_rm(text: str) -> float | None:
    m = RM_AMOUNT.search(text or "")
    if not m:
        return None
    try:
        return float(m.group(1).replace(",", ""))
    except ValueError:
        return None


def myr_to_usd_amount(myr: float) -> int:
    return round_to_10(myr * RATE)


def format_usd(myr: float) -> str:
    return f"${myr_to_usd_amount(myr):,}"


def git_show(rel: str) -> str | None:
    try:
        out = subprocess.check_output(
            ["git", "show", f"{REMOTE_REF}:{rel.replace(chr(92), '/')}"],
            cwd=ROOT,
            stderr=subprocess.DEVNULL,
        )
        return out.decode("utf-8", errors="replace")
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def convert_batch_source(text: str) -> str:
    def repl(m: re.Match[str]) -> str:
        myr = parse_rm(m.group(3))
        if myr is None:
            return m.group(0)
        return f"{m.group(1)}{m.group(2)}{format_usd(myr)}{m.group(4)}"

    return PRICE_KW.sub(repl, text)


def extract_span_prices(html: str) -> dict[str, str]:
    found: dict[str, str] = {}
    for m in re.finditer(
        r'<span class="(price(?:-orig)?)">\s*(RM\s*[\d,]+(?:\.\d+)?)\s*</span>',
        html,
        re.I,
    ):
        found[m.group(1).lower()] = m.group(2)
    return found


def extract_schema_myr_price(html: str) -> int | None:
    am = re.search(
        r'"price"\s*:\s*"(\d+(?:\.\d+)?)"[\s\S]{0,120}"priceCurrency"\s*:\s*"MYR"',
        html,
        re.I,
    )
    if not am:
        am = re.search(
            r'"priceCurrency"\s*:\s*"MYR"[\s\S]{0,120}"price"\s*:\s*"(\d+(?:\.\d+)?)"',
            html,
            re.I,
        )
    if not am:
        return None
    try:
        n = float(am.group(1))
    except ValueError:
        return None
    return myr_to_usd_amount(n)


def convert_schema_offers(html: str, usd_price: int | None) -> str:
    def price_num_repl(m: re.Match[str]) -> str:
        try:
            n = float(m.group(2))
        except ValueError:
            return m.group(0)
        # Convert large MYR tuition amounts still sitting in JSON
        if n >= 500 and '"priceCurrency":"USD"' not in m.group(0):
            # Only convert when MYR currency still present nearby — handled after
            return m.group(0)
        return m.group(0)

    out = html
    # Convert paired MYR offers
    def pair_repl(m: re.Match[str]) -> str:
        try:
            n = float(m.group(1))
        except ValueError:
            return m.group(0)
        usd = myr_to_usd_amount(n)
        return m.group(0).replace(m.group(1), str(usd)).replace("MYR", "USD")

    out = re.sub(
        r'"price"\s*:\s*"(\d+(?:\.\d+)?)"([\s\S]{0,120})"priceCurrency"\s*:\s*"MYR"',
        pair_repl,
        out,
        flags=re.I,
    )
    out = re.sub(
        r'"priceCurrency"\s*:\s*"MYR"([\s\S]{0,120})"price"\s*:\s*"(\d+(?:\.\d+)?)"',
        lambda m: m.group(0)
        .replace(m.group(2), str(myr_to_usd_amount(float(m.group(2)))))
        .replace("MYR", "USD"),
        out,
        flags=re.I,
    )
    out = SCHEMA_CURRENCY.sub(r"\1USD\2", out)

    if usd_price is None:
        return out

    def offer_repl(m: re.Match[str]) -> str:
        body = m.group(2)
        if re.search(r'"price"\s*:', body):
            body2 = re.sub(
                r'("price"\s*:\s*")[^"]*(")',
                rf"\g<1>{usd_price}\2",
                body,
                count=1,
            )
            if re.search(r'"priceCurrency"\s*:', body2):
                body2 = re.sub(
                    r'("priceCurrency"\s*:\s*")[^"]*(")',
                    r"\1USD\2",
                    body2,
                    count=1,
                )
            else:
                body2 = body2.rstrip() + f',\n    "priceCurrency":"USD"'
            return m.group(1) + body2 + m.group(3)

        if re.search(r'"@type"\s*:', body):
            body2 = re.sub(
                r'("@type"\s*:\s*"[^"]*"\s*,?)',
                rf'\1\n    "price":"{usd_price}",\n    "priceCurrency":"USD",',
                body,
                count=1,
            )
            return m.group(1) + body2 + m.group(3)

        inject = f'\n    "price":"{usd_price}",\n    "priceCurrency":"USD",'
        return m.group(1) + inject + body + m.group(3)

    return OFFER_BLOCK.sub(offer_repl, out)


def restore_batch(batch: Path) -> bool:
    academy = git_show(batch.name)
    if not academy:
        print(f"skip batch (no git): {batch.name}", file=sys.stderr)
        return False
    # Capture RM values first, then convert — PRICE_KW only matches RM strings
    rm_matches = list(PRICE_KW.finditer(academy))
    if not rm_matches:
        print(f"skip batch (no RM prices): {batch.name}", file=sys.stderr)
        return False
    usd_values = []
    for m in rm_matches:
        myr = parse_rm(m.group(3))
        if myr is None:
            continue
        usd_values.append(format_usd(myr))
    if not usd_values:
        return False
    cur = batch.read_text(encoding="utf-8", errors="replace")
    field_pat = re.compile(
        r"""\b(price_orig|price)(\s*=\s*)(["'])([^"']*)(\3)""",
        re.I,
    )
    matches = list(field_pat.finditer(cur))
    if len(matches) != len(usd_values):
        print(
            f"warn {batch.name}: current fields={len(matches)} usd={len(usd_values)}",
            file=sys.stderr,
        )
    it = iter(usd_values)
    out: list[str] = []
    last = 0
    for m in matches:
        out.append(cur[last : m.start()])
        try:
            val = next(it)
        except StopIteration:
            myr = parse_rm(m.group(4))
            val = format_usd(myr) if myr is not None else m.group(4)
        out.append(f"{m.group(1)}{m.group(2)}{m.group(3)}{val}{m.group(5)}")
        last = m.end()
    out.append(cur[last:])
    new = "".join(out)
    if new == cur:
        return False
    batch.write_text(new, encoding="utf-8", newline="\n")
    return True


def patch_html_file(path: Path) -> bool:
    rel = path.relative_to(ROOT).as_posix()
    cur = path.read_text(encoding="utf-8", errors="replace")
    academy = git_show(rel)
    spans = extract_span_prices(academy) if academy else extract_span_prices(cur)

    usd_from_price: int | None = None
    if "price" in spans:
        myr = parse_rm(spans["price"])
        if myr is not None:
            usd_from_price = myr_to_usd_amount(myr)

    new = cur
    if spans.get("price"):
        myr = parse_rm(spans["price"])
        if myr is not None:
            new = re.sub(
                r'(<span class="price">)\s*[^<]*?(</span>)',
                rf"\1{format_usd(myr)}\2",
                new,
                count=1,
                flags=re.I,
            )
    if spans.get("price-orig"):
        myr = parse_rm(spans["price-orig"])
        if myr is not None:
            new = re.sub(
                r'(<span class="price-orig">)\s*[^<]*?(</span>)',
                rf"\1{format_usd(myr)}\2",
                new,
                count=1,
                flags=re.I,
            )

    def span_rm(m: re.Match[str]) -> str:
        myr = parse_rm(m.group(0))
        if myr is None:
            return m.group(0)
        return f"{m.group(1)}{format_usd(myr)}{m.group(2)}"

    new = re.sub(
        r'(<span class="price(?:-orig)?">)\s*RM\s*[\d,]+(?:\.\d+)?\s*(</span>)',
        span_rm,
        new,
        flags=re.I,
    )

    if usd_from_price is None and academy:
        usd_from_price = extract_schema_myr_price(academy)
    if usd_from_price is None:
        usd_from_price = extract_schema_myr_price(new)

    new = convert_schema_offers(new, usd_from_price)

    if new == cur:
        return False
    path.write_text(new, encoding="utf-8", newline="\n")
    return True


def patch_schema_frag(path: Path) -> bool:
    rel = path.relative_to(ROOT).as_posix()
    cur = path.read_text(encoding="utf-8", errors="replace")
    academy = git_show(rel) or cur
    usd = extract_schema_myr_price(academy)
    slug = path.stem
    course_html = git_show(f"courses/{slug}.html") or ""
    spans = extract_span_prices(course_html)
    if usd is None and "price" in spans:
        myr = parse_rm(spans["price"])
        if myr is not None:
            usd = myr_to_usd_amount(myr)
    new = convert_schema_offers(cur, usd)
    if new == cur:
        return False
    path.write_text(new, encoding="utf-8", newline="\n")
    return True


def main() -> int:
    changed = 0
    for batch in sorted(ROOT.glob("_course_batch_*.py")):
        if restore_batch(batch):
            changed += 1
            print(f"batch: {batch.name}")

    html_paths = list(ROOT.glob("courses/*.html"))
    for name in (
        "ceh.html",
        "ccna.html",
        "python-bootcamp.html",
        "data-science-with-python.html",
    ):
        p = ROOT / name
        if p.exists():
            html_paths.append(p)

    for path in sorted(set(html_paths)):
        if patch_html_file(path):
            changed += 1
            print(f"html: {path.relative_to(ROOT).as_posix()}")

    schemas = ROOT / "_schemas"
    if schemas.is_dir():
        for path in sorted(schemas.glob("*.htmlfrag")):
            if patch_schema_frag(path):
                changed += 1
                print(f"schema: {path.name}")

    print(f"done, files changed: {changed}")
    sample = (ROOT / "_course_batch_microsoft.py").read_text(encoding="utf-8")
    m = re.search(r'price="[^"]+"', sample)
    print(f"microsoft first price: {m.group(0) if m else 'NONE'}")
    az = (ROOT / "courses" / "az-900.html").read_text(encoding="utf-8", errors="replace")
    sm = re.search(r'<span class="price">[^<]+</span>', az)
    print(f"az-900 enroll: {sm.group(0) if sm else 'NONE'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
