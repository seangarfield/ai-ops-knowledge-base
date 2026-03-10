# Codex Auth 403 Runbook

## Issue
Authentication request fails with HTTP 403.

## Typical Message
`Token exchange failed: token endpoint returned status 403 Forbidden`

## Quick Checks
1. Confirm account has product access.
2. Verify org/project scope and environment variables.
3. Ensure system time is correct.
4. Check proxy/firewall rules and outbound allowlist.
