#!/usr/bin/env python3
"""Zero-dependency Python 3 client for Grants.gov, USAspending.gov, and GrantPulse APIs."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

GRANTS_GOV_SEARCH2 = "https://api.grants.gov/v1/api/search2"
USASPENDING_AGENCIES = "https://api.usaspending.gov/api/v2/references/toptier_agencies/"
DEFAULT_BASE_URL = "https://grants.listingrail.com"


def _http_req(url: str, *, method: str = "GET", payload: dict[str, Any] | None = None, headers: dict[str, str] | None = None) -> bytes:
    hdrs = {"User-Agent": "us-federal-grant-alerts-usaspending-client/1.0", **(headers or {})}
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, method=method, headers=hdrs)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Grants.gov, USAspending.gov & GrantPulse client.")
    parser.add_argument("--base-url", default=os.environ.get("GRANTPULSE_BASE_URL", DEFAULT_BASE_URL))
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_gg = sub.add_parser("grants-gov", help="Query Grants.gov search2 API directly")
    p_gg.add_argument("--keyword", default="")
    p_gg.add_argument("--rows", type=int, default=10)

    p_usa = sub.add_parser("usaspending", help="Query USAspending.gov toptier_agencies directly")
    p_usa.add_argument("--limit", type=int, default=10)

    p_search = sub.add_parser("search", help="Search GrantPulse enriched live grants JSON")
    p_search.add_argument("--q", default="")
    p_search.add_argument("--eligibility", default="")
    p_search.add_argument("--category", default="")
    p_search.add_argument("--closing-within-days", type=int, default=None)
    p_search.add_argument("--limit", type=int, default=15)

    p_csv = sub.add_parser("export-csv", help="Download GrantPulse CSV (25 rows free; 5000 with API key)")
    p_csv.add_argument("--q", default="")
    p_csv.add_argument("--eligibility", default="")
    p_csv.add_argument("--api-key", default=os.environ.get("GRANTPULSE_API_KEY", ""))
    p_csv.add_argument("--out", default="-")

    args = parser.parse_args(argv)
    base = args.base_url.rstrip("/")

    if args.cmd == "grants-gov":
        body = {"keyword": args.keyword, "oppStatuses": "posted", "rows": args.rows}
        raw = json.loads(_http_req(GRANTS_GOV_SEARCH2, method="POST", payload=body).decode("utf-8"))
        hits = ((raw.get("data") or {}).get("oppHits")) or []
        print(json.dumps({"count": len(hits), "oppHits": hits}, indent=2))
        return 0

    if args.cmd == "usaspending":
        raw = json.loads(_http_req(USASPENDING_AGENCIES).decode("utf-8"))
        results = (raw.get("results") or [])[: args.limit]
        print(json.dumps({"count": len(results), "agencies": results}, indent=2))
        return 0

    if args.cmd == "search":
        params: dict[str, Any] = {"limit": args.limit}
        if args.q:
            params["q"] = args.q
        if args.eligibility:
            params["eligibility"] = args.eligibility
        if args.category:
            params["category"] = args.category
        if args.closing_within_days is not None:
            params["closing_within_days"] = args.closing_within_days
        qs = urllib.parse.urlencode(params)
        data = json.loads(_http_req(f"{base}/api/grants?{qs}").decode("utf-8"))
        print(json.dumps(data, indent=2))
        return 0

    if args.cmd == "export-csv":
        params = {}
        if args.q:
            params["q"] = args.q
        if args.eligibility:
            params["eligibility"] = args.eligibility
        qs = urllib.parse.urlencode(params)
        url = f"{base}/api/grants/export.csv" + (f"?{qs}" if qs else "")
        hdrs = {"X-API-Key": args.api_key} if args.api_key else {}
        csv_bytes = _http_req(url, headers=hdrs)
        if args.out == "-":
            sys.stdout.buffer.write(csv_bytes)
        else:
            Path(args.out).write_bytes(csv_bytes)
            print(f"Saved {len(csv_bytes)} bytes to {args.out}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
