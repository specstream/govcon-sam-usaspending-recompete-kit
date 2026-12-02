"""Federal contract awards under one NAICS code: who won, from which agency, for how much, and when it ends.

    python recipes/federal_awards.py 541512
    python recipes/federal_awards.py 541512 --rows --since 2026-10-01 --max-cents 500 --csv awards.csv
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from naics import naics_list  # noqa: E402
from specstream_lists import recipe  # noqa: E402

parser = argparse.ArgumentParser(add_help=False)
parser.add_argument("naics", nargs="?", default="541512")
parser.add_argument("--list", default="", help="any list path, such as one find_lists.py printed")
args, rest = parser.parse_known_args()

page = args.list or naics_list("awards", args.naics, f"/data/federal-awards/naics/{args.naics}")
if not page:
    raise SystemExit(f"No award list for NAICS {args.naics}. Try find_lists.py 'federal awards {args.naics}'.")
recipe(page, ["First action", "Recipient", "Agency", "Sub agency", "Total obligated", "Potential value", "Ends", "Set aside", "Source"], rest)
