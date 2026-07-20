---
description: >-
  Shared library hijacking notes for abusing missing or writable shared objects loaded by privileged Linux binaries.
icon: link
---

# Shared Library Hijacking

Shared library hijacking abuses the dynamic loader when a privileged binary loads a missing, writable, or attacker-controlled shared object. A malicious `.so` can execute code with the privileges of the loading process.

## Methodology

* Use `ldd`, `strace`, or error output to find missing or writable libraries.
* Confirm the library search path and whether the privileged binary loads the controlled object.
* Compile a minimal shared object payload and trigger the privileged binary.

## Quick Checks

```bash
ldd <binary>
strace -f <binary> 2>&1 | grep -i open
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-link" style="color:$primary;">:link:</i></h3></td><td><h4>libwelcome.so Shared Library Hijacking</h4></td><td>Shared Library Hijacking (libwelcome.so) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.</td><td><a href="libwelcome-shared-library-hijacking-linux-privilege-escalation.md">libwelcome-shared-library-hijacking-linux-privilege-escalation.md</a></td></tr></tbody></table>
