"""Open SAM.gov contract opportunities: title, agency, NAICS, set-aside and response deadline.

    python recipes/open_opportunities.py                 every notice due in the next 30 days
    python recipes/open_opportunities.py --naics 236220  the notices under one NAICS code
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from naics import naics_list  # noqa: E402
from specstream_lists import recipe  # noqa: E402

parser = argparse.ArgumentParser(add_help=False)
parser.add_argument("--naics", default="")
parser.add_argument("--list", default="", help="any list path, such as one find_lists.py printed")
args, rest = parser.parse_known_args()

page = args.list or "/data/open-contracts/closing/next-30-days"
if args.naics and not args.list:
    page = naics_list("open-contracts", args.naics, "/data/open-contracts/") or page
    if page.endswith("next-30-days"):
        print(f"No open notice list for NAICS {args.naics} today; showing every notice due in 30 days.\n")
recipe(page, ["Response deadline", "Title", "Department", "NAICS code", "Set-aside", "Notice type", "Place of performance state", "Source"], rest)
