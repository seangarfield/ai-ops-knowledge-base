# Runbook: Codex Login Error - Token Exchange 403 Forbidden

> 中文说明：本手册用于处理 Codex 登录阶段 `token exchange` 返回 `403 Forbidden` 的问题。

## Severity
Medium (can be High if blocking critical delivery workflows)

## Error Signature
`Token exchange failed: token endpoint returned status 403 Forbidden`

中文错误关键字：`Token exchange failed`、`403 Forbidden`

## Symptoms
- `codex login` fails consistently
- Browser/device login appears successful, but CLI returns 403
- Token exchange step fails after auth callback

## Likely Causes
1. Account/org lacks required entitlement or seat
2. Wrong organization/project context
3. Expired/revoked credentials cached locally
4. Corporate proxy/security gateway blocking token endpoint
5. System clock drift causing token validation failure

中文解读：
- 最常见的是账号权限、组织上下文错误，或企业网络策略拦截。

## Preconditions
- User can access network and identity provider
- Codex CLI installed and in `PATH`
- Correct account is used for login

## Diagnostic Steps
1. Check CLI and environment:
   - `codex --version`
   - `env | grep -E 'CODEX|OPENAI|ORG|PROJECT'`
2. Retry login with clean session:
   - Remove local auth cache (path depends on platform/CLI config)
   - Re-run `codex login`
3. Verify identity/entitlement:
   - Confirm user has active seat/subscription
   - Confirm org/project membership and role
4. Validate endpoint reachability:
   - Test HTTPS connectivity to auth/token endpoint through corporate network
5. Check local time sync:
   - Ensure NTP/system time is accurate

中文建议：
- 先查“权限与组织上下文”，再查“网络与时间同步”，能最快定位大多数 403 场景。

## Remediation Steps
1. Re-authenticate with correct account and org context
2. Clear stale local credentials and tokens
3. Update CLI to latest supported version
4. Correct or remove invalid org/project env vars
5. Allowlist required auth/token domains in proxy/firewall
6. If entitlement issue: ask org admin to grant required access

## Validation
- `codex login` completes without 403
- Subsequent authenticated command succeeds (for example: `codex run "health check"`)

中文验收标准：
- 登录成功且后续受保护命令可正常执行，即可判定修复完成。

## Escalation
Escalate to platform/admin team if:
- Entitlements are confirmed but 403 persists
- Multiple users in same org are affected
- Endpoint-level blocking is suspected in enterprise network controls

## Data to Include in Escalation
- Timestamp and timezone of failed attempt
- CLI version and OS
- Redacted command output/error trace
- Network path details (VPN/proxy on/off)
- User/org/project identifiers (non-secret)

## Prevention
- Standardize CLI version via internal tooling
- Document required org/project setup
- Add auth endpoint allowlist to baseline network policy
- Add periodic token/login health checks in onboarding scripts
