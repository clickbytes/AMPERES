"""Render the frozen case grid from the archived analytic output, without a new solve."""

import json
import math
from pathlib import Path

from compare import check

HERE = Path(__file__).resolve().parent


def render():
    directory = HERE / "runs" / "first"
    check(directory)
    rows = json.loads((directory / "analytic.stdout").read_bytes())
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="950" height="510" viewBox="0 0 950 510" role="img">',
        '<title>Minimum discharge to leakage rate ratio for 80% net recovery</title>',
        '<desc>First-order model. Required rate ratios scale linearly with hold duration for each cost. Both axes are logarithmic.</desc>',
        '<rect width="950" height="510" rx="8" fill="#f8fafc"/>',
        '<g font-family="Segoe UI, Arial, sans-serif" fill="#142d45" font-size="16">',
        '<text x="34" y="40" font-weight="700" font-size="24">How fast must discharge be relative to leakage?</text>',
        '<text x="34" y="70">80% net recovery in one hour · ideal collection · first-order model</text>',
        '<text x="34" y="111" font-weight="600">Minimum rate ratio</text>',
    ]

    def x(hours):
        return 119 + 534 * math.log(hours) / math.log(720)

    def y(gain):
        return 418 - 71 * (math.log10(gain) - 1)

    for tick in (10, 100, 1000, 10000, 100000):
        pos = y(tick)
        svg.extend([
            f'<path d="M119 {pos}H653" stroke="#cdd8e1"/>',
            f'<text x="103" y="{pos + 5}" text-anchor="end">{tick:,}×</text>',
        ])
    for hours, label in ((1, "1 h"), (24, "24 h"), (168, "7 days"), (720, "30 days")):
        pos = x(hours)
        svg.extend([
            f'<path d="M{pos} 134V418" stroke="#cdd8e1"/>',
            f'<text x="{pos}" y="446" text-anchor="middle">{label}</text>',
        ])
    svg.append('<text x="386" y="483" text-anchor="middle">Hold time · both axes logarithmic</text>')
    svg.append('<text x="698" y="111" font-weight="600">Cost / initial work</text>')
    for cost, color, dy, dash in [(0.15, "#9d3d11", 0, "9 4"), (0.05, "#4e489c", -5, "4 3"), (0, "#006755", 13, "none")]:
        line = [r for r in rows if r["cost"] == cost]
        points = " ".join(f'{x(r["ratio"]):.2f},{y(r["gain"]):.2f}' for r in line)
        svg.append(f'<polyline points="{points}" stroke="{color}" stroke-width="3" stroke-dasharray="{dash}" fill="none"/>')
        for r in line:
            svg.append(f'<circle cx="{x(r["ratio"]):.2f}" cy="{y(r["gain"]):.2f}" r="5" fill="{color}"/>')
        end = y(line[-1]["gain"])
        svg.extend([
            f'<path d="M659 {end:.2f}L690 {end + dy:.2f}" stroke="{color}"/>',
            f'<text fill="{color}" x="698" y="{end + dy + 5:.2f}" font-weight="600">{cost:.0%} · {line[-1]["gain"]:,.0f}× at 30 days</text>',
        ])
    svg.extend(['</g>', '</svg>'])
    return "\n".join(svg) + "\n"


if __name__ == "__main__":
    (HERE / "rate-ratios.svg").write_text(render(), encoding="utf-8", newline="\n")
