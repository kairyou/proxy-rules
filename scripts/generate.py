"""Generate domain suffix lists for three clients using only the standard library."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"


def generate():
    seen = set()
    outputs = {}
    for name in ("private", "vps"):
        domains = []
        source = ROOT / "sources" / f"{name}.txt"
        for line_no, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
            domain = line.partition("#")[0].strip()
            if not domain:
                continue
            if len(domain) > 253 or not re.fullmatch(rf"{LABEL}(?:\.{LABEL})+", domain):
                raise ValueError(f"{source}:{line_no}: invalid domain {domain}")
            for other in seen:
                if ("." + domain).endswith("." + other) or ("." + other).endswith("." + domain):
                    raise ValueError(f"Overlapping suffixes: {domain}, {other}")
            seen.add(domain)
            domains.append(domain)
        if not domains:
            raise ValueError(f"Empty source: {source}")
        domains.sort()
        outputs[f"surge/{name}.list"] = "".join(f"DOMAIN-SUFFIX,{d}\n" for d in domains)
        outputs[f"egern/{name}.yaml"] = "domain_suffix_set:\n" + "".join(
            f'  - "{d}"\n' for d in domains
        )
        rule = {"version": 2, "rules": [{"domain_suffix": domains}]}
        outputs[f"sing-box/{name}.json"] = json.dumps(rule, indent=2) + "\n"
    return outputs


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
