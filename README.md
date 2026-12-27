# Proxy rules

Two public domain suffix lists for Surge, Egern and sing-box. Each suffix matches the domain and its subdomains. Select the routing policy in your client.

- `private` covers networking tools, V2EX and other personal sites. The name is a policy label. This list is public and does not define private IP ranges.
- `vps` covers hosting providers, reviews, hosting communities and relay services.

## Subscriptions

| Client | Private | VPS |
| --- | --- | --- |
| Surge | [private.list](https://raw.githubusercontent.com/kairyou/proxy-rules/main/surge/private.list) | [vps.list](https://raw.githubusercontent.com/kairyou/proxy-rules/main/surge/vps.list) |
| Egern | [private.yaml](https://raw.githubusercontent.com/kairyou/proxy-rules/main/egern/private.yaml) | [vps.yaml](https://raw.githubusercontent.com/kairyou/proxy-rules/main/egern/vps.yaml) |
| sing-box | [private.json](https://raw.githubusercontent.com/kairyou/proxy-rules/main/sing-box/private.json) | [vps.json](https://raw.githubusercontent.com/kairyou/proxy-rules/main/sing-box/vps.json) |

Use the JSON files as source-format rule sets in sing-box. In first-match configurations, place more specific exceptions before these lists.

## Maintenance

Edit `sources/private.txt` or `sources/vps.txt` using one lowercase domain per line. Lines beginning with `#` are comments. Keep credentials and internal hostnames out of these public files.

Run `python scripts/generate.py` with Python 3.9+ and commit the generated files with their sources. Run `python scripts/generate.py --check` to verify all six outputs. Overlapping suffixes are rejected across both lists.
