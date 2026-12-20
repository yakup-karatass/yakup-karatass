"""Refresh the "Recently active" section of the profile README.

Lists the public, non-fork repositories that were pushed to most recently.
"""

import json
import os
import pathlib
import re
import urllib.request

USER = "yakup-karatass"
SKIP = {USER}
LIMIT = 5
README = pathlib.Path(__file__).parent / "README.md"


def fetch_repos():
    url = f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=100&type=owner"
    request = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request) as response:
        return json.load(response)


def render(repos):
    lines = []
    for repo in repos:
        if repo["fork"] or repo["private"] or repo["name"] in SKIP:
            continue
        description = (repo["description"] or "").strip().rstrip(".")
        line = f"- [{repo['name']}]({repo['html_url']})"
        if description:
            line += f": {description}"
        line += f" <sub>({repo['pushed_at'][:10]})</sub>"
        lines.append(line)
        if len(lines) == LIMIT:
            break
    return "\n".join(lines)


def main():
    text = README.read_text(encoding="utf-8")
    block = render(fetch_repos())
    updated = re.sub(
        r"(<!-- recent starts -->\n).*?(<!-- recent ends -->)",
        lambda m: f"{m.group(1)}{block}\n{m.group(2)}",
        text,
        flags=re.DOTALL,
    )
    README.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
