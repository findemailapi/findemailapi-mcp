# FindEmailAPI · Email and domain checks

Try a sample without a key. The examples make read-only requests to [FindEmailAPI](https://findemailapi.com) and send no email. Use synthetic or authorized inputs. Query strings can appear in logs.

## Before you connect a workflow

- [Try the signup filter lab](https://findemailapi.github.io/disposable-email-signups/) to compare exact and suffix matches on fictional domains.
- [Estimate verification credits offline](verification-cost.md) using counts from a completed batch.
- [Check the MCP connection](remote-mcp.md) before running a paid lookup.

## n8n workflows

Download a JSON file, choose **Import from File** in the workflow editor and run **Execute workflow**. Inspect the last node before connecting any downstream actions. Each workflow starts manually and is inactive on import.

| Workflow | Input | Output |
|---|---|---|
| [Signup review](n8n/signup-review.json) | Domain only | Route disposable domains to manual review |
| [Mail audit](n8n/mail-audit.json) | Company domains | Missing MX, SPF and DMARC records |
| [Contact precheck](n8n/address-precheck.json) | Email | Review or proceed to mailbox verification |
| [Pattern review](n8n/pattern-review.json) | First name, last name and domain | Unverified address candidates |
| [Disposable list search](n8n/domain-list.json) | Domain fragment | Separate substring and exact matches |
| [Lead triage](n8n/lead-triage.json) | Name and company domain | Flag domain issues before researching candidates |

## Postman collection

Import [the collection](FindEmailAPI.postman_collection.json) and run the six requests. Each includes two tests for HTTP success and an uncharged response. For other clients, import the [OpenAPI definition](free-api.openapi.json).

## Clay table recipe

Start with a column named **Domain** containing a bare domain such as `example.org`. Add an HTTP API enrichment. Disable automatic runs while testing. Check your workspace plan before enabling a paid feature.

1. Choose GET and enter `https://findemailapi.com/v1/tools/disposable`.
2. Set the query parameter `domain` to the **Domain** column using the column picker. Add `ch` with the fixed value `clay`. No authorization header is required.
3. Run one row. Map `data.is_disposable` to a Boolean column. Send true or missing values to review. False means the domain was not flagged by this check.
4. For eligible rows, repeat with `https://findemailapi.com/v1/domain/health`. Map `data.has_mx`, `data.has_spf` and `data.has_dmarc`. Keep failed or rate-limited requests separate from negative answers.

A passing domain check cannot establish that an individual mailbox exists. [Read the API guide](https://findemailapi.com/docs/) or contact support@findemailapi.com.
