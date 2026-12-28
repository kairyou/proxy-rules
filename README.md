# Proxy rules

`private` is one public list of 21 domain suffixes for Surge, Egern and sing-box. It covers networking tools, community sites, hosting providers, reviews and relay services. Each suffix matches the domain and its subdomains. The name is a routing label. The list contains no private IP ranges.

## Subscriptions

| Client | Private |
| --- | --- |
| Surge | [private.list](https://testingcf.jsdelivr.net/gh/kairyou/proxy-rules/surge/private.list) |
| Egern | [private.yaml](https://testingcf.jsdelivr.net/gh/kairyou/proxy-rules/egern/private.yaml) |
| sing-box | [private.json](https://testingcf.jsdelivr.net/gh/kairyou/proxy-rules/sing-box/private.json) |

Choose the routing policy in your client. Place specific exceptions before this list in first-match configurations. For sing-box, use the JSON file as a source-format rule set. A locally cached copy allows startup even when the download host is unavailable.

After updating, check that the file contains all 21 suffixes. These URLs use the default version so clients can follow updates. If you publish a release tag, verify that the CDN still serves the intended list.

## Maintenance

Edit `sources/private.txt` using one lowercase domain per line. Use `#` headings to group related suffixes. Surge and Egern retain the headings. The JSON file follows the same order without comments. Duplicate and overlapping suffixes are rejected. Keep credentials and internal hostnames out of this public file.

Run `python scripts/generate.py` with Python 3.9+ and commit the three generated files together with the source. Run `python scripts/generate.py --check` to detect missing or stale outputs.