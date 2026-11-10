---
title: "Python Library Hijacking | Linux Privilege Escalation"
description: >-
  Python library hijacking notes for abusing import resolution order and writable working directories during sudo-executed Python scripts.
icon: python
layout:
  title:
    visible: true
---

# Python Library Hijacking

Python library hijacking abuses Python import resolution when a privileged script imports modules from a writable location. By placing a malicious module earlier in the import path, the attacker can execute code as the privileged user.

## Methodology

* Identify privileged Python scripts and imported modules.
* Check `sys.path`, the working directory, and writable module directories.
* Create a controlled module with the expected name and trigger the privileged script.

## Quick Checks

```bash
python3 -c "import sys; print('/n'.join(sys.path))"
find / -name '*.py' -writable 2>/dev/null
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-python" style="color:$primary;">:python:</i></h3></td><td><h4>Python hashlib Hijacking</h4></td><td>Python Library Hijacking (hashlib) notes for Linux privilege escalation, with enumeration steps, exploitation examples, and reporting-focused validation.</td><td><a href="python-library-hijacking-hashlib-linux-privilege-escalation.md">python-library-hijacking-hashlib-linux-privilege-escalation.md</a></td></tr></tbody></table>
