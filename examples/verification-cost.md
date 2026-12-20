# How many credits does a catch-all email check use?

A standalone FindEmailAPI verification costs 0.2 credits for a definitive classification, including `catch_all`. An `unknown` result costs zero. A catch-all server accepts arbitrary recipient names, so the specific inbox is still unconfirmed.

## Worked example: 100 completed checks

Suppose a signup import has 100 distinct addresses. These are example counts, not a measured delivery rate.

| Result | Addresses | Credits | Next step |
|---|---:|---:|---|
| valid | 72 | 14.4 | Keep the existing consent and suppression checks |
| invalid | 10 | 2.0 | Ask for a correction |
| catch_all | 9 | 1.8 | Keep separate from confirmed mailboxes |
| disposable | 3 | 0.6 | Review the signup policy |
| unknown | 6 | 0 | Retry later if still needed |

The total is **18.8 credits** for 94 billable checks. Only 72 addresses passed. The nine catch-all results and six unknowns leave 15 mailboxes unconfirmed.

For a hypothetical flat fee of 0.2 credits per check, the same input would cost 20 credits. The difference here is 1.2 credits. If every result is definitive, the two models cost the same. Compare the [current price schedule](https://findemailapi.com/prices.json) before converting credits to money.

## Reproduce the estimate offline

Run this command from the repository root. The [script](verification-cost.py) accepts counts only. It makes no network requests.

```sh
python3 examples/verification-cost.py --valid 72 --invalid 10 --catch-all 9 --disposable 3 --unknown 6
```

Use completed, deduplicated results from a single verification batch. Exclude transport errors and skipped rows. This estimate does not cover work email lookups or separate repeated requests. The billing fields in the actual response take precedence.

## Check an existing result in an MCP client

Ask the client to read the `findemailapi://guides/verification` resource and summarize your counts. Do not paste the list or run another verification. For an authorized single verification, parse the JSON string in `result.content[0].text` after checking `result.isError`. The parsed object contains `billing.credits_used` and `billing.credits_remaining`. The REST API instead uses `meta.billing`.

[Bulk verification guide](https://findemailapi.com/bulk-email-verifier/) · [Remote MCP examples](remote-mcp.md)
