---
icon: database
description: MSSQL exploitation notes for credential testing, mssqlclient access, xp_cmdshell, PowerShell payload delivery, and reverse shells.
layout:
  description:
    visible: false
---

# MSSQL - 1433

MSSQL often provides a direct path from valid credentials to command execution. Validate logins, check privileges, enable or abuse `xp_cmdshell` when possible, and use controlled payload delivery for reverse shells.

## Notes

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>RCE Exploitation</strong></td><td>Use valid MSSQL access, xp_cmdshell, and hosted PowerShell payloads.</td><td><a href="mssql-exploitation-rce.md">mssql-exploitation-rce.md</a></td></tr></tbody></table>
