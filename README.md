# Proxy rules

## Third-party rule sets

Use domain rules to match services and IP ranges to match networks. The examples use different file formats. Check each source for a format your client supports before subscribing.

| Use case | Examples | Source |
| --- | --- | --- |
| Web services and messaging | [Google](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/google.list), [Microsoft](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/microsoft.list), [Telegram](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/telegram.list) | [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) |
| Video streaming | [YouTube](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/youtube.list), [Netflix](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/netflix.list) | [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) |
| AI services | [OpenAI](https://raw.githubusercontent.com/VPSDance/ai-proxy-rules/main/rules/surge/openai.list), [Anthropic](https://raw.githubusercontent.com/VPSDance/ai-proxy-rules/main/rules/surge/anthropic.list), [full AI collection](https://raw.githubusercontent.com/VPSDance/ai-proxy-rules/main/rules/surge/all.list) | [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules) |
| Developer tools and network diagnostics | [`tools`](https://raw.githubusercontent.com/VPSDance/ai-proxy-rules/main/custom/surge/tools.list), [`ip-check`](https://raw.githubusercontent.com/VPSDance/ai-proxy-rules/main/custom/surge/ip-check.list) | [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules) |
| Regional and service IP ranges | [China](https://raw.githubusercontent.com/Loyalsoldier/geoip/release/text/cn.txt), [Telegram](https://raw.githubusercontent.com/Loyalsoldier/geoip/release/text/telegram.txt) | [Loyalsoldier/geoip](https://github.com/Loyalsoldier/geoip) |
| Local networks | [LAN IP ranges](https://raw.githubusercontent.com/SukkaW/Surge/master/Source/ip/lan.conf) | [SukkaW/Surge](https://github.com/SukkaW/Surge) |

Subscribe to `tools` and `ip-check` separately. Neither is included in the AI collections.

If your client uses the first matching rule, put specific rules first. For example, place OpenAI before the full AI collection to handle it separately.

## Additional rule set

This repository maintains `extra`, a separate set of domain suffixes. Each suffix matches the domain itself and all its subdomains.

| Client | Subscription |
| --- | --- |
| Surge | [extra.list](https://testingcf.jsdelivr.net/gh/kairyou/proxy-rules@main/surge/extra.list) |
| Egern | [extra.yaml](https://testingcf.jsdelivr.net/gh/kairyou/proxy-rules@main/egern/extra.yaml) |
| sing-box | [extra.json](https://testingcf.jsdelivr.net/gh/kairyou/proxy-rules@main/sing-box/extra.json) |

For sing-box, select the `source` format for the JSON file.

### Maintenance

1. Edit `sources/extra.txt` using one lowercase domain per line. Keep credentials and internal hostnames out of this public file. Optional `#` headings appear in the Surge and Egern files. The JSON file preserves the order without comments.
2. Run `python scripts/generate.py` with Python 3.9 or later. The generator rejects duplicate and overlapping suffixes.
3. Run `python scripts/generate.py --check` to detect missing or stale outputs. Commit the source and all three generated files together.
4. Run `python -m unittest discover -s tests` and verify the three `@main` subscriptions after publishing. CDN caches may take time to refresh.
