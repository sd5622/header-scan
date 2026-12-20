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
