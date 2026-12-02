"""Federal prime contracts that expire by the end of 2028 under one NAICS code: the incumbent, agency,
value and end date. Your recompete pipeline.

    python recipes/expiring_contracts.py 541512
    python recipes/expiring_contracts.py 541512 --window next-180-days
    python recipes/expiring_contracts.py 236220 --rows --max-cents 500 --csv recompetes.csv
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

parser = argparse.ArgumentParser(add_help=False)
parser.add_argument("naics", nargs="?", default="541512")
parser.add_argument("--window", choices=["next-180-days"], help="only contracts ending in the next 180 days")
parser.add_argument("--list", default="", help="any list path, such as one find_lists.py printed")
args, rest = parser.parse_known_args()

page = f"/data/expiring-contracts/window/{args.window}/{args.naics}" if args.window else f"/data/expiring-contracts/naics/{args.naics}"
page = args.list or page
recipe(page, ["Expiration date", "Incumbent contractor", "Agency", "Sub agency", "Potential value USD", "Set aside", "Place state", "Source"], rest)
