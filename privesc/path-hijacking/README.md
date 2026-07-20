---
description: >-
  PATH hijacking privilege escalation notes for relative binary calls, writable PATH precedence, and malicious command replacement.
icon: route
---

# PATH Hijacking

PATH hijacking abuses privileged programs or scripts that call commands without absolute paths. If the attacker controls a directory earlier in `PATH`, the privileged process can execute the attacker's binary.

## Methodology

* Identify privileged scripts or binaries that call tools by name instead of full path.
* Confirm the execution environment and writable directories in `PATH`.
* Place a controlled executable with the expected name and trigger the privileged workflow.

## Quick Checks

```bash
echo $PATH
strings <binary> | head
ltrace <binary> 2>/dev/null
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>PATH Hijacking test.c</h4></td><td>Practical path hijacking test.c checks and exploitation examples for Linux privilege escalation.</td><td><a href="path-hijacking-test.c-linux-privilege-escalation.md">path-hijacking-test.c-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>PATH Hijacking with tar</h4></td><td>Practical path hijacking with tar checks and exploitation examples for Linux privilege escalation.</td><td><a href="path-hijacking-tar-linux-privilege-escalation.md">path-hijacking-tar-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>PATH Hijacking with gzip</h4></td><td>Practical path hijacking with gzip checks and exploitation examples for Linux privilege escalation.</td><td><a href="path-hijacking-gzip-linux-privilege-escalation.md">path-hijacking-gzip-linux-privilege-escalation.md</a></td></tr></tbody></table>


<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>PATH Hijacking test.c</h4></td><td>Practical path hijacking test.c checks and exploitation examples for Linux privilege escalation.</td><td><a href="path-hijacking-test.c-linux-privilege-escalation.md">path-hijacking-test.c-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>PATH Hijacking with tar</h4></td><td>Practical path hijacking with tar checks and exploitation examples for Linux privilege escalation.</td><td><a href="path-hijacking-tar-linux-privilege-escalation.md">path-hijacking-tar-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>PATH Hijacking with gzip</h4></td><td>Practical path hijacking with gzip checks and exploitation examples for Linux privilege escalation.</td><td><a href="path-hijacking-gzip-linux-privilege-escalation.md">path-hijacking-gzip-linux-privilege-escalation.md</a></td></tr></tbody></table>
