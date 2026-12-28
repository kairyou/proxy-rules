"""Generate a shared domain suffix list for three clients using the standard library."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"


def generate():
    source = ROOT / "sources/private.txt"
    domains = []
    surge = []
    egern = ["domain_suffix_set:"]
    for line_no, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if line.startswith("#"):
            surge.append(line)
            egern.append(f"  {line}")
            continue
        domain = line.partition("#")[0].strip()
        if not domain:
            continue
        if len(domain) > 253 or not re.fullmatch(rf"{LABEL}(?:\.{LABEL})+", domain):
            raise ValueError(f"{source}:{line_no}: invalid domain {domain}")
        for other in domains:
            if ("." + domain).endswith("." + other) or ("." + other).endswith("." + domain):
                raise ValueError(f"{source}:{line_no}: overlapping suffixes: {domain}, {other}")
        domains.append(domain)
        surge.append(f"DOMAIN-SUFFIX,{domain}")
        egern.append(f'  - "{domain}"')
    if not domains:
        raise ValueError(f"Empty source: {source}")
    rule = {"version": 2, "rules": [{"domain_suffix": domains}]}
    return {
        "surge/private.list": "\n".join(surge) + "\n",
        "egern/private.yaml": "\n".join(egern) + "\n",
        "sing-box/private.json": json.dumps(rule, indent=2) + "\n",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on missing or stale files")
    args = parser.parse_args()
    for file, text in generate().items():
        path = ROOT / file
        data = text.encode("utf-8")
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                raise SystemExit(f"Regenerate {file} with python scripts/generate.py")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
