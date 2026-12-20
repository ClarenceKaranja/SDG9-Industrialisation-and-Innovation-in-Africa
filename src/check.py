"""Check the published figures against the raw files, without using build.py.

Run:  python src/check.py
"""
import sys

from checklib import claims, expect, finish, headline, opening, points_match, read


def main():
    """Run every check."""
    head, data = opening()
    made, net = ({c: {y: v for y, v in line.items() if y >= 2000} for c, line in read(code).items()} for code in ("NV.IND.MANF.ZS", "IT.NET.USER.ZS"))
    research = read("GB.XPD.RSDV.GD.ZS")
    points_match(data, {"made": (made, 1), "net": (net, 1)})
    both = [c for c in data["countries"] if {2000, 2024} <= set(made.get(c, {}))]
    africa = [c for c in both if data["countries"][c]["region"] == "SSF"]
    fell = {c for c in both if made[c][2024] < made[c][2000]}
    spend = {c: max((y, v) for y, v in research[c].items() if y >= 2015) for c, p in data["countries"].items()
             if p["region"] == "SSF" and any(y >= 2015 for y in research.get(c, {}))}
    shown = {r[0]: (r[2], r[3]) for r in data["research"]}
    expect(set(shown) == set(spend) and all(shown[c][0] == y and abs(shown[c][1] - v) < 0.00501 for c, (y, v) in spend.items()), "research figures match the raw file")
    expect(all(0 < v < 10 for _, v in spend.values()), "research figures are possible values")
    top = max(spend, key=lambda c: spend[c][1])
    expect(head.pop("top") == data["countries"][top]["name"], "the highest research spender is named correctly")
    start = min(net["SSF"])
    headline(head, {
        "first": 2000, "year": 2024, "last": max(made["SSF"]), "africa": made["SSF"][2025], "africa_2000": made["SSF"][2000], "world": made["WLD"][2025],
        "kenya": made["KEN"][2025], "kenya_2000": made["KEN"][2000], "countries": len(both), "fell": len(fell), "africa_countries": len(africa), "africa_fell": len(fell & set(africa)),
        "net_first": start, "net_then": net["SSF"][start], "net": net["SSF"][2025], "research_n": len(spend), "top_value": spend[top][1],
    }, dict.fromkeys(("kenya", "kenya_2000", "net_then", "net"), 0.5001) | {"top_value": 0.00501})
    claims(f"Manufacturing made up {head['africa']}% of Sub-Saharan Africa's economy in 2025, down from {head['africa_2000']}% in 2000")
    return finish()


if __name__ == "__main__":
    sys.exit(main())
