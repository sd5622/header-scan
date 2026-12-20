# header-scan

**批量检查网站的 HTTP 安全响应头。零依赖。**

一条命令扫一批 URL，报告 HSTS、CSP、X-Content-Type-Options、X-Frame-Options 等安全头是否配置——给自己的站点做安全自检，或批量检查一串 URL。

## 用法

```bash
python3 header_scan.py https://example.com https://another.com
python3 header_scan.py --json https://example.com
```

输出列：`HSTS ✓/✗`、`CSP ✓/✗`、`XCTO ✓/✗`、`XFO ✓/✗`、`RP`、`PP`。

## License

MIT

## Related

Part of a zero-dependency tool family by [@sd5622](https://github.com/sd5622): [oai-probe](https://github.com/sd5622/oai-probe) · [llm-quota](https://github.com/sd5622/llm-quota) · [star-report](https://github.com/sd5622/star-report) · [key-pool](https://github.com/sd5622/key-pool) · [header-scan](https://github.com/sd5622/header-scan) · [json-diff](https://github.com/sd5622/json-diff) · [md-link-check](https://github.com/sd5622/md-link-check) · [ua-parser](https://github.com/sd5622/ua-parser) · [jwt-tool](https://github.com/sd5622/jwt-tool) · [hash-tool](https://github.com/sd5622/hash-tool)
