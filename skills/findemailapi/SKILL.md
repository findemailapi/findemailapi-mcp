---
name: findemailapi-email-finder
description: Find and verify B2B work emails via FindEmailAPI's waterfall API & Remote MCP. Not found = 0 credits charged.
---

# FindEmailAPI — B2B Work Email Finder & Deliverability Skill

Use this skill when the user wants to:
1. Find verified B2B work emails from a contact's name and company domain.
2. Verify an email address or CSV list before sending cold outreach (filter bounces, disposable inboxes, catch-all domains).
3. Inspect a domain's MX records, mail gateway, SPF, and DMARC configuration for free.

## Setup (Remote MCP — Zero Install)

Use the hosted Streamable HTTP endpoint below. Omit headers for the public DNS check or an OAuth connection. For static credentials, use a client secret setting with environment substitution. Never ask for a key in chat.
```json
{
  "mcpServers": {
    "findemailapi": {
      "url": "https://findemailapi.com/mcp?ch=directory",
      "headers": {
        "Authorization": "Bearer $FINDEMAILAPI_API_KEY"
      }
    }
  }
}
```

Need a free key (20 verified emails, no card required)?
Sign in at https://findemailapi.com/dashboard/ to copy the key.

## Available MCP Tools
- `check_domain_email_health` — **FREE, no API key needed**. Run this first to confirm a company domain has valid MX records.
- `find_work_email` — Waterfall lookup + verification (**1 credit ONLY on valid/actionable email; 0 on miss**).
- `verify_email` — Deep deliverability verification (**0.2 credits; 0 on unknown**).
- `get_account_balance` — Check remaining credits (**0 credits**).

## Recommended Agent Workflow
1. Always call `check_domain_email_health` first if unsure whether the company domain is active.
2. Call `find_work_email` with clean `first_name`, `last_name`, and bare `domain` (e.g. `example.org`).
3. Check `result.isError` first. Parse the JSON in `result.content[0].text` and read `billing.credits_used` for paid MCP calls. REST responses use `meta.billing`. Keep catch-all and unknown results out of the valid count.
4. Only use for legitimate B2B business outreach; never target personal consumer emails.
