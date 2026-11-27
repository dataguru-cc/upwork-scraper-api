"""Upwork scraper API: DataGuru Python SDK example.

Runs DataGuru's Upwork APIs and prints the JSON they return:
  - Upwork Freelancer Search: $0.0012 per successful request ($1.20 per 1,000)
  - Upwork Freelancer Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py upwork-freelancer-search
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def upwork_freelancer_search(dg):
    """Upwork Freelancer Search: Search Upwork freelancers by skill or keyword and get matching talent with names, titles, hourly rates, Job Success Scores, badges, earnings, locations, skills and profile links."""
    return dg.call(
        "upwork-freelancer-search",
        query="react developer",
    )


def upwork_freelancer_details(dg):
    """Upwork Freelancer Details. Finds a URL with Upwork Freelancer Search first (both calls are billed)."""
    results = upwork_freelancer_search(dg)
    url = first_url(results, r"https://www\.upwork\.com/freelancers/[\w%./?=&~-]+")
    return dg.call("upwork-freelancer-details", profile_url=url)


EXAMPLES = {
    "upwork-freelancer-search": upwork_freelancer_search,
    "upwork-freelancer-details": upwork_freelancer_details,
}
DEFAULT = ['upwork-freelancer-search', 'upwork-freelancer-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
