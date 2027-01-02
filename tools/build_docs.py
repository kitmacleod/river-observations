"""Make the parts of the documentation that come from files in this repository.

Run this before Quarto, which reads the files it makes before it can run a script itself.
It writes to _generated/, which is not committed.
"""
import csv
import math
import re
from pathlib import Path
from statistics import fmean, pstdev

ROOT = Path(__file__).resolve().parents[1]
CHESS = ROOT / "data" / "chess_model_comparison_1999_2008.csv"
MODELS = {"hbv": "HBV", "topmodel": "TOPMODEL", "g2g_mean": "G2G (1 km)"}
STATUS = re.compile(r"(Proposed|Accepted|Superseded)\b.*")


def kge(sim: list[float], obs: list[float]) -> float:
    """Kling-Gupta efficiency (2009): 1 is a perfect match."""
    ms, mo, ss, so = fmean(sim), fmean(obs), pstdev(sim), pstdev(obs)
    r = fmean((s - ms) * (o - mo) for s, o in zip(sim, obs)) / (ss * so)
    return 1 - math.sqrt((r - 1) ** 2 + (ss / so - 1) ** 2 + (ms / mo - 1) ** 2)


def quantile(values: list[float], q: float) -> float:
    v = sorted(values)
    at = q * (len(v) - 1)
    low = math.floor(at)
    return v[low] + (at - low) * (v[min(low + 1, len(v) - 1)] - v[low])


def volume_error(sim: list[float], obs: list[float]) -> float:
    return 100 * (sum(sim) / sum(obs) - 1)


def chess_scores(rows: list[dict]) -> dict:
    """Scores on the weekly days, and mean flow for every day of June to August 2006."""
    rows = [r for r in rows if r["gauge_m3s"] not in ("", "nan")]
    weekly = [r for r in rows if r["weekly_sample"] == "1"]
    summer = [r for r in rows if r["date"][:7] in ("2006-06", "2006-07", "2006-08")]
    get = lambda part, name: [float(r[f"{name}_m3s"]) for r in part]
    dry_limit = quantile(get(weekly, "gauge"), 0.1)
    dry = [r for r in weekly if float(r["gauge_m3s"]) <= dry_limit]
    out = {"days": len(weekly), "gauge": {"summer": fmean(get(summer, "gauge"))}}
    for m in MODELS:
        out[m] = {
            "kge": kge(get(weekly, m), get(weekly, "gauge")),
            "volume": volume_error(get(weekly, m), get(weekly, "gauge")),
            "dry": volume_error(get(dry, m), get(dry, "gauge")),
            "summer": fmean(get(summer, m)),
        }
    return out


def chess_table(s: dict) -> str:
    row = lambda label, gauge, key, fmt: "| " + " | ".join(
        [label, gauge, *(format(s[m][key], fmt) + ("%" if fmt == "+.0f" else "") for m in MODELS)]) + " |"
    return "\n".join([
        "| | Gauge | " + " | ".join(MODELS.values()) + " |",
        "| --- | --- | --- | --- | --- |",
        row("Overall score (KGE, 1 is perfect)", "–", "kge", ".2f"),
        row("Error in total flow", "–", "volume", "+.0f"),
        row("Error on the driest tenth of days", "–", "dry", "+.0f"),
        row("Mean flow, June to August 2006 (m³/s)", f"{s['gauge']['summer']:.3f}", "summer", ".3f"),
        "",
        f": River Chess at Rickmansworth. Scores use one day a week from 1999 to 2008, {s['days']} days. "
        "The 2006 means use every day.",
        "",
    ])


def adr_index(folder: Path) -> str:
    lines = ["| No. | Decision | Status |", "| --- | --- | --- |"]
    for n, path in enumerate(sorted(folder.glob("[0-9]*.md")), 1):
        text = path.read_text(encoding="utf-8")
        title = re.search(r'^title: "(\d{4})\. (.+)"$', text, re.M)
        status = re.search(r"^\*\*Status:\*\* (.+)$", text, re.M)
        if not title or title[1] != path.name[:4] or int(title[1]) != n:
            raise SystemExit(f"{path.name}: needs the line 'title: \"{n:04d}. Title\"', and numbers must not skip")
        if not status or not STATUS.match(status[1]):
            raise SystemExit(f"{path.name}: needs a '**Status:**' line: Proposed, Accepted or Superseded")
        # The path starts with / because the list is included in pages at different levels.
        lines.append(f"| [{title[1]}](/adr/{path.name}) | {title[2]} | {STATUS.match(status[1])[1]} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    out = ROOT / "_generated"
    out.mkdir(exist_ok=True)
    with CHESS.open(encoding="utf-8") as f:
        scores = chess_scores(list(csv.DictReader(f)))
    (out / "chess.md").write_text(chess_table(scores), encoding="utf-8")
    # Without its heading, because the page has its own.
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").removeprefix("# Changelog\n")
    (out / "changelog.md").write_text(changelog, encoding="utf-8")
    (out / "adr-index.md").write_text(adr_index(ROOT / "adr"), encoding="utf-8")


if __name__ == "__main__":
    main()
