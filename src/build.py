"""Turn the raw World Bank files into the results tables and the dashboard data.

Run from anywhere:  python src/build.py
"""
import pandas as pd

import worldbank as wb

MADE, NET, RESEARCH = "NV.IND.MANF.ZS", "IT.NET.USER.ZS", "GB.XPD.RSDV.GD.ZS"
FIRST, YEAR, LAST = 2000, 2024, 2025


def change(made, people):
    """Manufacturing share in both years, for countries that have both."""
    table = pd.DataFrame({"country": people["name"], "region": people["region"], "then": made[FIRST], "now": made[YEAR]}).reindex(people.index).dropna()
    table["change"] = table["now"] - table["then"]
    return table


def research_africa(research, people):
    """Latest research spending since 2015 for each country in Sub-Saharan Africa."""
    rows = []
    for code in people.index[people["region"] == "SSF"].intersection(research.index):
        line = research.loc[code, 2015:].dropna()
        if len(line):
            rows.append((code, people.loc[code, "name"], int(line.index[-1]), round(float(line.iloc[-1]), 2)))
    return pd.DataFrame(rows, columns=["code", "country", "year", "share"]).sort_values(["share", "country"], ascending=[False, True])


def main():
    """Build everything."""
    made, net, research = (wb.load(c) for c in (MADE, NET, RESEARCH))
    people = wb.countries(MADE)
    table, spend = change(made, people), research_africa(research, people)
    africa = table[table["region"] == "SSF"]
    start = int(net.loc["SSF"].first_valid_index())
    head = {
        "first": FIRST, "year": YEAR, "last": LAST,
        "africa": round(made.loc["SSF", LAST], 1), "africa_2000": round(made.loc["SSF", FIRST], 1), "world": round(made.loc["WLD", LAST], 1),
        "kenya": round(made.loc["KEN", LAST]), "kenya_2000": round(made.loc["KEN", FIRST]),
        "countries": len(table), "fell": int((table["change"] < 0).sum()), "africa_countries": len(africa), "africa_fell": int((africa["change"] < 0).sum()),
        "net_first": start, "net_then": round(net.loc["SSF", start]), "net": round(net.loc["SSF", LAST]),
        "research_n": len(spend), "top": spend.iloc[0]["country"], "top_value": float(spend.iloc[0]["share"]),
    }
    wb.write_table("manufacturing_change", table.round(1).rename_axis("code").reset_index())
    wb.write_table("research_spending_africa", spend)
    wb.publish(9, head, {"made": made.loc[:, FIRST:], "net": net.loc[:, FIRST:]}, people, research=spend.to_numpy().tolist())
    return table, spend


if __name__ == "__main__":
    main()
