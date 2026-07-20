---
description: >-
  Linux capabilities privilege escalation notes for cap_setuid, cap_dac_read_search, GTFOBins, Python, Perl, Vim, tac, and tar abuse.
icon: spinner
---

# Linux Capabilities

Linux capabilities split root privileges into granular rights that can be assigned to binaries. Dangerous capabilities such as `cap_setuid+ep`, `cap_dac_read_search+ep`, or file write capabilities can bypass normal user restrictions.

## Methodology

* Enumerate file capabilities and identify binaries with dangerous privilege bits.
* Check GTFOBins and language-specific payloads for shell, read, write, or setuid abuse.
* Prefer minimal validation commands before attempting a root shell.

## Quick Checks

```bash
getcap -r / 2>/dev/null
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>Vim Capabilities</h4></td><td>Use capability-enabled Vim to read or modify protected files.</td><td><a href="capabilities-vim-linux-privilege-escalation.md">capabilities-vim-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>Python Capabilities</h4></td><td>Use Python capabilities such as cap_setuid to obtain root execution.</td><td><a href="python-capabilities/README.md">python-capabilities/</a></td></tr><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>tar Capabilities</h4></td><td>Abuse tar capabilities for protected file access or execution.</td><td><a href="capabilities-tar-linux-privilege-escalation.md">capabilities-tar-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>Perl Capabilities</h4></td><td>Use dangerous Perl capabilities to read files or execute as root.</td><td><a href="capabilities-perl-linux-privilege-escalation.md">capabilities-perl-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>tac Capabilities</h4></td><td>Read protected files through a capability-enabled tac binary.</td><td><a href="capabilities-tac-linux-privilege-escalation.md">capabilities-tac-linux-privilege-escalation.md</a></td></tr></tbody></table>


<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>Vim Capabilities</h4></td><td>Use capability-enabled Vim to read or modify protected files.</td><td><a href="capabilities-vim-linux-privilege-escalation.md">capabilities-vim-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>Python Capabilities</h4></td><td>Use Python capabilities such as cap_setuid to obtain root execution.</td><td><a href="python-capabilities/README.md">python-capabilities/</a></td></tr><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>tar Capabilities</h4></td><td>Abuse tar capabilities for protected file access or execution.</td><td><a href="capabilities-tar-linux-privilege-escalation.md">capabilities-tar-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>Perl Capabilities</h4></td><td>Use dangerous Perl capabilities to read files or execute as root.</td><td><a href="capabilities-perl-linux-privilege-escalation.md">capabilities-perl-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-spinner" style="color:$primary;">:spinner:</i></h3></td><td><h4>tac Capabilities</h4></td><td>Read protected files through a capability-enabled tac binary.</td><td><a href="capabilities-tac-linux-privilege-escalation.md">capabilities-tac-linux-privilege-escalation.md</a></td></tr></tbody></table>
