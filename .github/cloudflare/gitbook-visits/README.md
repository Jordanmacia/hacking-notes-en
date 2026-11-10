# GitBook statistics on Cloudflare Workers

Daily update at **00:00 mainland Spain time (`Europe/Madrid`)**, independent of
GitHub Actions and your computer. Daylight saving time is handled automatically.
The Worker calls GitBook analytics and GitHub's Contents API to update only the statistics
block in `Jordanmacia/hacking-notes-en`, branch `main`, file `README.md`.
No public HTTP endpoint, domain, database, or storage service is required.

The local installer resolves only `api.github.com` and `api.gitbook.com` using
Cloudflare's public DNS (`1.1.1.1` / `1.0.0.1`) because the local connection's DNS
failed to resolve GitHub during setup. This is isolated to that Node process:
system DNS settings are unchanged and HTTPS hostname/certificate verification
remains enabled. Other hosts keep system DNS. The deployed Worker uses its native
network stack and does not need this local workaround.

## Activate from your terminal

You need a Cloudflare account with Workers Free, Node.js 22+, npm, and Python 3.
Deployment is done directly with Wrangler, without a GitHub integration or build workflow.

```bash
cd /home/jordan/Desktop/hacking-notes/hacking-notes-en/.github/cloudflare/gitbook-visits
npm ci
npm test
npm run check
npm run login
python3 setup.py
```

The installer asks for both tokens with hidden input. Do not paste them into chat:

- **GitHub:** create a fine-grained personal access token owned by Jordanmacia,
  select **Only select repositories → hacking-notes-en**, then **Contents → Read and write**.
  Use an expiration date and renew the token before it expires. No Actions, Workflows,
  Administration, or account permissions are required. Contents write is repository-wide;
  GitHub does not restrict this token to a single file. The code restricts its target.
- **GitBook:** use a token with access to this site's analytics; grant the narrowest
  permissions available. The organization and site IDs are already configured.

The installer first makes a real read-only check of both APIs. On failure it stops
without deploying and lets you retry with the tokens retained only in process memory,
replace them, or exit. Its local status file records only safe error codes, never
credentials. It then deploys with updates disabled, uploads both tokens as
Cloudflare encrypted secrets, deploys the enabled configuration, and publishes the
first update from the terminal using the same updater code. Tokens are passed in
memory, never written into the project or command arguments. Cloudflare must be
trusted with these secrets. If interrupted before the last deployment, the Worker
remains disabled; rerun the installer to finish.

An active Cloudflare login is required. `account_id` is pinned to the account selected
during setup, so future deployments do not depend on the current default account.
Cloudflare also requires an account-level workers.dev subdomain to register cron
triggers, even with public Worker URLs disabled. The account subdomain is
`jordanmacia-notes.workers.dev`; this Worker does not publish an HTTP endpoint on it.

## Verify and maintain

Cloudflare dashboard → Workers & Pages → `hacking-notes-gitbook-visits`:

1. Settings → Trigger Events: verify `0 22 * * *` and `0 23 * * *`.
2. Settings → Variables and Secrets: verify the two encrypted secret names,
   `GITHUB_TOKEN` and `GITBOOK_TOKEN`, and `UPDATES_ENABLED=true`.
3. Observability: check the first scheduled invocation for `updated` or `unchanged`.
   Cron changes may take up to 15 minutes to propagate. Cloudflare uses UTC;
   the Worker checks `controller.scheduledTime` in `Europe/Madrid` and only the
   midnight trigger calls the APIs. The other invocation logs `skipped` and returns.
   This covers both winter and summer without monthly or annual maintenance.

`npm run logs` streams live logs while your terminal is open; stored invocation
logs are available in Cloudflare. Logs contain result codes and commit IDs, not tokens
or remote response bodies. No external email notification is configured.

The old **Update GitBook visits** workflow in GitHub Actions was disabled and its
workflow file removed from GitHub and this checkout. It remains available in Git
history if rollback is ever needed.

On November 10, 2026 the first midnight invocation ran but failed because Workers
does not support `redirect: "error"`. Requests now use `redirect: "manual"` and
reject non-2xx responses, so credentials are never forwarded through redirects.
A real Cloudflare scheduled test at 15:05 UTC successfully updated GitHub in
commit `73ee096736490e8e37e3b31caa92ca2b174755c1` (75,639 visitors, 95,808 views),
using 5 ms of CPU. The final midnight schedules were restored immediately;
there are no temporary every-minute schedules. The next midnight run uses the
same verified updater with the tested Madrid time guard.

To return to Actions later, first pause this Worker, restore the workflow file
from Git history, and re-enable it in GitHub. This avoids duplicate updates and
requires resolving the GitHub billing block separately.

Pause updates without deleting secrets:

```bash
npm exec -- wrangler deploy --var UPDATES_ENABLED:false
```

Resume: `npm run deploy`. Rotate a secret with
`npm exec -- wrangler secret put GITHUB_TOKEN` (or `GITBOOK_TOKEN`).
Revoke expired or replaced tokens at the provider. Enable 2FA on both accounts.

Deployment dependencies and temporary files may be removed after deployment:
the remote cron does not use them. Run `npm ci` to restore local tools when needed,
then log in again before deploying. Closing the local Wrangler login session does
not revoke the two secrets stored in the Worker.

## Cost

This setup adds no paid plan, domain purchase, database, storage binding, or external
scheduling service. Workers Free covers the two daily trigger invocations, with one
actual update. Stay on Workers Free; exceeding its limits can make invocations fail.
No billing permissions were granted to the deployment login, so it cannot inspect
or change existing paid subscriptions in the account. Check the account's billing
dashboard to confirm its current plan; no guarantee is made about unrelated charges.

## Failure behavior and limits

- Missing/invalid statistics, ambiguous markers, API errors, and invalid credentials
  cancel the update. Unknown metrics are rejected instead of fabricated.
- GitBook stripping HTML comments is supported when exactly one existing English
  statistics paragraph remains. No other content is reformatted.
- The README is fetched fresh each time. Its SHA is sent with the write, so concurrent
  edits result in a conflict instead of an overwrite. Read-only API calls retry up
  to three times on connection failures. A GitHub write is never automatically
  retried after a lost response; the next daily schedule reads the current state.
- `[skip ci]` in the commit message avoids triggering unrelated push workflows.
- Workers Free currently limits CPU time to 10 ms per invocation; network waits do
  not count. Requests are few, but production CPU usage must be checked after the
  first scheduled run. Free service has no guaranteed execution time or uptime.
- Branch rules can reject direct updates; they are not bypassed by the installer.
- Automated tests cover simulated APIs and native workerd fetch behavior, including
  rejecting redirects without forwarding secrets. They do not replace checking
  real scheduled invocations in Observability after deployment.

References: [Cron Triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/),
[Secrets](https://developers.cloudflare.com/workers/configuration/secrets/),
[Request redirect modes](https://developers.cloudflare.com/workers/runtime-apis/request/),
[Workers limits](https://developers.cloudflare.com/workers/platform/limits/).
