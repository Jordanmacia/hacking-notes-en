---
title: "Python Capabilities Abuse | Linux Privilege Escalation"
description: >-
  Python capability abuse for Linux privilege escalation through cap_setuid and GTFOBins payloads.
icon: spinner
layout:
  title:
    visible: true
---

# Python Capabilities

Linux capabilities split root privileges into granular rights that can be assigned to binaries. Dangerous capabilities such as `cap_setuid+ep`, `cap_dac_read_search+ep`, or file write capabilities can bypass normal user restrictions.

## Methodology

* Enumerate file capabilities and identify binaries with dangerous privilege bits.
* Check GTFOBins and language-specific payloads for shell, read, write, or setuid abuse.
* Prefer minimal validation commands before attempting a root shell.

## Quick Checks

```bash
getcap -r / 2>/dev/null
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>Python 3.8 Capabilities</h4></td><td>Capabilities (Python3.8) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.</td><td><a href="capabilities-python3.8-linux-privilege-escalation.md">capabilities-python3.8-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>Python 3.10 Capabilities</h4></td><td>Capabilities (Python3.10) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.</td><td><a href="capabilities-python3.10-linux-privilege-escalation.md">capabilities-python3.10-linux-privilege-escalation.md</a></td></tr></tbody></table>
