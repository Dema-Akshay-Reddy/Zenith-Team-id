"""Usage: python build_data.py Zenith2k26_Team_Details.xlsx FirstRound_Results.xlsx
Rewrites the TEAMS / RESULTS block in index.html in place.
Only public fields are embedded (no email, mobile, rank)."""
import sys, json, re
import pandas as pd

teams_x, results_x = sys.argv[1], sys.argv[2]
t = pd.read_excel(teams_x, sheet_name="Teams").fillna("")
r = pd.read_excel(results_x, sheet_name="Final_Results").fillna("")

TEAMS = [dict(id=str(x["ID"]).strip(), name=str(x["Team Name"]).strip(),
              count=int(x["Team Count"]) if str(x["Team Count"]).strip() else 0,
              leader=str(x["Team Leader Name"]).strip(),
              org=str(x["Team Leader Organisation"]).strip()) for _, x in t.iterrows()]
RESULTS = {str(x["Team ID"]).strip(): str(x["Domain"]).strip() for _, x in r.iterrows()}

missing = [k for k in RESULTS if k not in {x["id"] for x in TEAMS}]
if missing: print("WARNING: in results but not master list:", missing)

block = ("const TEAMS = " + json.dumps(TEAMS, ensure_ascii=False) + ";\n"
         "const RESULTS = " + json.dumps(RESULTS, ensure_ascii=False) + ";\n")
html = open("index.html", encoding="utf-8").read()
html = re.sub(r"const TEAMS = \[.*?\n\];\nconst RESULTS = \{.*?\n\};\n", lambda m: block, html, flags=re.S)
open("index.html", "w", encoding="utf-8").write(html)
print(f"Embedded {len(TEAMS)} teams, {len(RESULTS)} shortlisted.")
