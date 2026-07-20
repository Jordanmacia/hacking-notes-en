---
icon: circle-nodes
description: SNMP enumeration notes for community strings, OID walking, information disclosure, credentials, and scheduled task leaks.
layout:
  description:
    visible: false
---

# SNMP - 161

SNMP can leak hostnames, processes, installed software, users, credentials, and scheduled jobs when weak community strings are exposed. Always walk the service and review output for operational secrets.

## Notes

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Password Leak</strong></td><td>Recover readable data from hexadecimal SNMP output.</td><td><a href="snmp-information-leakage-password.md">snmp-information-leakage-password.md</a></td></tr><tr><td><strong>Cron Job Leak</strong></td><td>Review SNMP walk output for credentials and scheduled task clues.</td><td><a href="snmp-information-leakage-cron-job.md">snmp-information-leakage-cron-job.md</a></td></tr></tbody></table>


<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Password Leak</strong></td><td>Recover readable data from hexadecimal SNMP output.</td><td><a href="snmp-information-leakage-password.md">snmp-information-leakage-password.md</a></td></tr><tr><td><strong>Cron Job Leak</strong></td><td>Review SNMP walk output for credentials and scheduled task clues.</td><td><a href="snmp-information-leakage-cron-job.md">snmp-information-leakage-cron-job.md</a></td></tr></tbody></table>
