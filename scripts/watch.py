"""List GitHub issue links in tracked workaround comments. Use --check for live status."""
import argparse
import re
import subprocess

MARKER = re.compile(r"\b(?:workaround|temporary|hack|remove when|remove after)\b", re.I)
ISSUE = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)/issues/([0-9]+)\b", re.ASCII)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="query github.com using gh")
    args = parser.parse_args()
    result = subprocess.run(
        ["git", "grep", "--full-name", "-n", "-I", "-z", "-F", "https://github.com/", "--", ":/"],
        stdout=subprocess.PIPE,
    )
    if result.returncode > 1:
        return result.returncode
    cache = {}
    failed = False
    for line in result.stdout.decode("utf-8", "replace").split("\n"):
        fields = line.split("\0", 2)
        if len(fields) != 3 or not MARKER.search(fields[2]):
            continue
        for repo, number in ISSUE.findall(fields[2]):
            if any(part in (".", "..") for part in repo.split("/")):
                continue
            key = f"{repo}#{number}"
            if args.check and key not in cache:
                try:
                    cache[key] = subprocess.check_output(
                        ["gh", "api", "--hostname", "github.com", f"repos/{repo}/issues/{number}",
                         "--jq", '[.state, (.state_reason // "unspecified")] | join(" ")'],
                        text=True, stderr=subprocess.DEVNULL, timeout=15,
                    ).strip() or "unknown"
                except (OSError, subprocess.SubprocessError):
                    cache[key] = "unknown"
                failed |= cache[key] == "unknown"
            print(f"{fields[0]}:{fields[1]}  {key}  {cache.get(key, 'unchecked')}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
