# FindEmailAPI — Waterfall B2B Email Finder, Bulk Verifier & Remote MCP

[![MCP Badge](https://lobehub.com/badge/mcp/findemailapi-findemailapi-mcp)](https://lobehub.com/mcp/findemailapi-findemailapi-mcp)

[Website](https://findemailapi.com) · [Remote MCP](https://findemailapi.com/email-verification-mcp/) · [Bulk verifier](https://findemailapi.com/bulk-email-verifier/)

**FindEmailAPI** is a Waterfall B2B Work Email Finder, Bulk Email Verifier, and zero-install Hosted Remote MCP Server.

- **Pay only on verified outcomes**: Misses and `unknown` verifications always cost **0 credits**.
- **20 free trial credits (no card required)**: Equals **20 verified email lookups** or **100 free bulk email verifications** (0.2 credits/check).
- **100% free public endpoints (no API key)**: Domain MX/SPF/DMARC health (`/v1/domain/health`), Disposable Email Checker (`/v1/tools/disposable`), and Company Email Format Finder (`/v1/tools/patterns`).

## 1. Connect Hosted Remote MCP (Zero Local Install)

[Run a no-key connection test](examples/remote-mcp.md) to list tools, check a domain and review verification results using counts alone.

If your client supports the hosted OAuth flow, connect without the headers block. Review the credit charges before granting access. You can revoke all connected apps under **Dashboard → Connected apps**. Never paste a key or token into a chat.

For clients that use a static key, get a key from the [dashboard](https://findemailapi.com/dashboard/). Replace the placeholder in your local client settings and keep the key out of source control. For the free domain health check, omit the headers block.

```json
{
  "mcpServers": {
    "findemailapi": {
      "url": "https://findemailapi.com/mcp?ch=directory",
      "headers": {
        "Authorization": "Bearer YOUR_API_KEY"
      }
    }
  }
}
```

## 2. Bulk Email Verifier API (Up to 100 Emails / Batch, JSON or CSV)

```bash
curl -X POST https://findemailapi.com/v1/email/verify/bulk \
  -H "Authorization: Bearer $FINDEMAILAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"format":"json","emails":["alex@example.org","ops@example.org"]}'
```

[Calculate the cost of a mixed batch](examples/verification-cost.md) with counts only. See how catch-all and unknown results affect the total.

Try the free web precheck or use trial credits for deep verification at https://findemailapi.com/bulk-email-verifier/

## 3. Waterfall B2B Work Email Finder API

```bash
curl -X POST https://findemailapi.com/v1/email/find \
  -H "Authorization: Bearer $FINDEMAILAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"first_name":"Alex","last_name":"Morgan","domain":"example.org","verify":true}'
```

## 4. Free Public Tools (0 Credits, No API Key)

| Tool | What you can do |
| --- | --- |
| [Email extractor](https://findemailapi.com/email-extractor/) | Extract and deduplicate addresses from text. |
| [Email checker](https://findemailapi.com/email-checker/) | Inspect syntax and mail records before deep verification. |
| [Work email finder](https://findemailapi.com/find-email-address/) | Generate possible addresses from a name and company domain. |
| [Disposable email domains](https://findemailapi.com/disposable-email-domains/) | Check temporary domains or download a list. |

```bash
# Check MX, SPF, DMARC & common company email formats
curl "https://findemailapi.com/v1/domain/health?domain=example.org"

# Block disposable / temporary signups
curl "https://findemailapi.com/v1/tools/disposable?email=test@throwaway-demo.invalid"
```

## Links & Machine-Readable Docs
- Interactive Bulk Email Verifier: https://findemailapi.com/bulk-email-verifier/
- Email Verification MCP Guide: https://findemailapi.com/email-verification-mcp/
- Company Email Format Finder: https://findemailapi.com/tools/email-pattern-finder/
- OpenAPI 3.1 Spec: https://findemailapi.com/openapi.json
- LLM Knowledge Pack: https://findemailapi.com/llms.txt

## Python SDK

From the repository root, run this free example with Python 3.9 or newer.

```python
from sdk.python.findemailapi import FindEmailAPI

client = FindEmailAPI()
print(client.domain_health("findemailapi.com")["data"]["domain"])
```

For authenticated calls, set `FINDEMAILAPI_API_KEY` in your environment. See the [agent skill](skills/findemailapi/SKILL.md) for the four available tools.

Contact [support@findemailapi.com](mailto:support@findemailapi.com) for help.

## Workflow examples

[Try six n8n workflows, a Postman collection and a Clay table recipe](examples/README.md) with the free endpoints. No API key required.
