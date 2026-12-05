#!/usr/bin/env python3
"""Open Features' New feature window on this Mac with a prompt filled in. It never sends anything.

Builds a `features://new` prompt link (or `features://new?pr=…` for a pull request) and opens it. Features
puts the words in the New feature composer of the product that has this GitHub repository; the user reads
them, picks the agent and mode, and presses Send.

  send_to_features.py --prompt "…"            the prompt as an argument
  send_to_features.py < prompt.md             or on standard input
  options: --repo owner/name | --no-repo      default: this checkout's origin, if it is on GitHub
           --pr owner/name/123 or its URL      a follow-up on that pull request
           --print                             print the link instead of opening it
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from urllib.parse import quote, urlsplit

MAX_PROMPT = 8_000  # Features opens nothing for a longer prompt rather than cut it short
INSTALL = ("Features for Mac doesn't seem to be installed. Install it from "
           "https://getfeatures.app/download?c=skill-send-to-features or with "
           "`brew install --cask conceited-software/tap/features`.")


def origin(cwd: str | None = None) -> str | None:
    """This checkout's origin as `owner/name` (github.com) or `https://host/owner/name`, never with
    credentials; None outside a Git checkout or without an origin."""
    try:
        remote = subprocess.run(["git", "remote", "get-url", "origin"], cwd=cwd, capture_output=True,
                                text=True, timeout=10).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None
    if not remote:
        return None
    scp = re.fullmatch(r"(?:[^@/]+@)?([^:/]+):(.+)", remote)  # git@github.com:owner/name.git
    if scp and "://" not in remote:
        host, path = scp.group(1), scp.group(2)
    else:
        parts = urlsplit(remote)
        host, path = parts.hostname or "", parts.path  # hostname drops any user:token@
    path = path.strip("/").removesuffix(".git")
    segments = path.split("/")
    if not host or len(segments) < 2:
        return None
    slug = "/".join(segments[-2:])
    return slug if host == "github.com" else f"https://{host}/{slug}"


def link(prompt: str, repo: str | None, pr: str | None) -> str:
    query = []
    if pr:
        query.append("pr=" + quote(pr, safe=""))
    if prompt:
        query.append("prompt=" + quote(prompt, safe=""))
    if repo and not pr:
        query.append("repo=" + quote(repo, safe=""))
    return "features://new?" + "&".join(query)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--prompt", help="the prompt (default: standard input)")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--repo", help="owner/name of the GitHub repository whose product should get the feature")
    group.add_argument("--no-repo", action="store_true", help="let Features use the product in its front window")
    parser.add_argument("--pr", help="a pull request (owner/name/123 or its URL) to follow up on")
    parser.add_argument("--print", action="store_true", dest="print_only", help="print the link, don't open it")
    options = parser.parse_args()

    prompt = (options.prompt if options.prompt is not None else sys.stdin.read()).strip()
    if not prompt and not options.pr:
        print("Nothing to send: give a prompt with --prompt or on standard input.", file=sys.stderr)
        return 2
    if len(prompt) > MAX_PROMPT:
        print(f"The prompt is {len(prompt)} characters; Features takes at most {MAX_PROMPT}. "
              "Shorten it, or put the details in a file in the repository and point to it.", file=sys.stderr)
        return 2
    repo = None if options.no_repo else (options.repo or origin())
    url = link(prompt, repo, options.pr)
    if options.print_only:
        print(url)
        return 0
    if sys.platform != "darwin":
        print("Features runs on macOS only. The link to open there:\n" + url, file=sys.stderr)
        return 1
    opened = subprocess.run(["open", url], capture_output=True, text=True)
    if opened.returncode != 0:
        print(INSTALL, file=sys.stderr)
        return 1
    where = f" for {repo}" if repo and not options.pr else (f" for {options.pr}" if options.pr else "")
    print(f"Opened Features' New feature{where} with the prompt filled in. Nothing is sent until you press Send there.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
