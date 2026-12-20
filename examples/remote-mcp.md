# Test the hosted FindEmailAPI MCP server without a key

If your client connects but shows no tools, try the requests below in one terminal. They use public DNS data and do not spend credits or send email. Each response should carry the same ID as its request.

## Check the connection and list tools

```bash
mcp() {
  curl -fsS --max-time 20 'https://findemailapi.com/mcp?ch=directory' \
    -H 'Content-Type: application/json' \
    -H 'Accept: application/json, text/event-stream' \
    --data-binary "$1"
}
mcp '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"docs-check","version":"1.0.0"}}}'
mcp '{"jsonrpc":"2.0","method":"notifications/initialized"}'
mcp '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

Look for `check_domain_email_health` in `result.tools`. If you see HTML, check that your client is using the endpoint above. The path with a trailing slash, `/mcp/`, opens the guide.

## Inspect a domain before checking a mailbox

```bash
mcp '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"check_domain_email_health","arguments":{"domain":"findemailapi.com"}}}'
```

Read `result.content[0].text`. MX records tell you where a domain receives mail. SPF and DMARC describe sender authentication. None of these records can tell you whether an individual mailbox exists.

## Connect an account for protected tools

Start with `get_account_balance` to test the connection without spending credits. A request without authorization to the directory endpoint returns HTTP 401 with a `WWW-Authenticate` challenge. In a supported OAuth client, follow the sign-in and consent prompts. The domain check stays available without signing in.

A successful balance response shows your plan, monthly usage and remaining credits. To disconnect, visit [Connected apps](https://findemailapi.com/oauth/manage). Disconnecting revokes all connected apps and leaves your API key intact.

If `result.isError` is true, read the message before retrying. A successful HTTP response alone does not mean a tool succeeded. To check a specific mailbox, use the connected account or configure a key in the client’s secret settings, then call `verify_email`. A definitive check costs 0.2 credits. An unknown result costs zero.

## Review a batch without sharing the email list

```bash
mcp '{"jsonrpc":"2.0","id":4,"method":"resources/read","params":{"uri":"findemailapi://guides/verification"}}'
mcp '{"jsonrpc":"2.0","id":5,"method":"prompts/get","params":{"name":"review_verification_results","arguments":{}}}'
```

The resource returns a status guide in `result.contents[0].text`. The prompt returns a message in `result.messages[0].content.text` that you can give to your assistant with the counts from an existing check.

For example, if 80 of 100 addresses are valid, 12 catch-all and 8 unknown, report 80 passing checks. Keep the remaining two groups separate. A catch-all domain accepts arbitrary recipients, while an unknown result means the check was inconclusive.

To run a new batch, use the [bulk REST endpoint](https://findemailapi.com/docs/) with up to 100 addresses per request. Reading the resource or prompt never starts a batch.
