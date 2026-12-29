#!/usr/bin/env python3
"""
Wait until GitHub Pages has published a commit. Used by the IndexNow
workflow, so search engines are only told about pages that are live.

A deploy takes about 4 to 10 minutes, so a fixed pause is either too short
(the new pages still answer 404) or a waste. This script looks up the
"pages-build-deployment" run of the commit and polls it until it succeeds.

  * The run succeeded: exit 0.
  * The run was replaced by a newer push (GitHub cancels it), or it failed
    and a newer one succeeded: the newer deploy contains this commit too,
    so its success also counts.
  * Nothing succeeded within the time limit: exit 1. The job turns red and
    no ping goes out. Once the site is deployed, use "Re-run failed jobs"
    on that run: it keeps the original push, so the same pages are sent.

No third-party dependencies. In a workflow GITHUB_REPOSITORY, GITHUB_SHA
and GITHUB_TOKEN come from the environment; the job needs `actions: read`.

Usage:
    python3 scripts/wait-for-pages.py
    python3 scripts/wait-for-pages.py --sha <full sha> --timeout 60
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

PAGES_WORKFLOW = "dynamic/pages/pages-build-deployment"


def fetch_runs(repo, token):
    """The newest Pages runs on main, as the API returns them."""
    url = (f"https://api.github.com/repos/{repo}/actions/runs"
           "?event=dynamic&branch=main&per_page=50")
    headers = {"Accept": "application/vnd.github+json",
               "User-Agent": "wait-for-pages"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        runs = json.load(r)["workflow_runs"]
    return [r for r in runs if r["path"] == PAGES_WORKFLOW]


def state_of(runs, sha):
    """(is the commit live, one line that says why)."""
    own = [r for r in runs if r["head_sha"] == sha]
    if not own:
        return False, "no Pages run for this commit yet"
    first = min(r["run_number"] for r in own)
    done = [r for r in runs if r["run_number"] >= first and r["conclusion"] == "success"]
    if done:
        run = min(done, key=lambda r: r["run_number"])
        if run["head_sha"] == sha:
            return True, f"Pages run {run['run_number']} published this commit"
        return True, f"Pages run {run['run_number']} ({run['head_sha'][:8]}) published it with a newer commit"
    newest = max((r for r in runs if r["run_number"] >= first), key=lambda r: r["run_number"])
    return False, f"Pages run {newest['run_number']}: {newest['conclusion'] or newest['status']}"


def main():
    parser = argparse.ArgumentParser(description="Wait until GitHub Pages has published a commit.")
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY"))
    parser.add_argument("--sha", default=os.environ.get("GITHUB_SHA"))
    parser.add_argument("--timeout", type=int, default=1800, help="Seconds before giving up (default 1800).")
    parser.add_argument("--interval", type=int, default=15, help="Seconds between checks (default 15).")
    args = parser.parse_args()
    if not args.repo or not args.sha:
        parser.error("--repo and --sha are needed outside a workflow.")

    token = os.environ.get("GITHUB_TOKEN")
    start, last = time.monotonic(), None
    while True:
        try:
            live, why = state_of(fetch_runs(args.repo, token), args.sha)
        except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
            live, why = False, f"GitHub API: {e}"  # often passes on its own: ask again
        waited = int(time.monotonic() - start)
        if why != last:
            print(f"[{waited:>4} s] {why}", flush=True)
            last = why
        if live:
            return 0
        if waited + args.interval > args.timeout:
            print(f"Not published after {waited} s, so nothing is sent. "
                  "Re-run this job once the site is deployed.", file=sys.stderr)
            return 1
        time.sleep(args.interval)


if __name__ == "__main__":
    sys.exit(main())
