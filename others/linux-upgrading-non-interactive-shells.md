---
description: >-
  Offensive security notes for Elevating Linux Non-Interactive Shells, with
  practical commands, exploitation workflow, validation steps, and pentesting
  context.
icon: folder-tree
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Elevating Linux Non-Interactive Shells

#### Once you have access to the Linux server, here are the commands to perform for terminal processing. This will allow you to work much more efficiently and above all more comfortably:

```bash
script /dev/null -c bash
#contrôle Z

stty raw -echo; fg
reset xterm
export TERM=xterm
export SHELL=bash
stty rows 44 columns 184
```

```bash
python3 -c 'import pty; pty.spawn("/bin/bash")'
#contrôle Z

stty raw -echo; fg
reset xterm
export TERM=xterm
export SHELL=bash
stty rows 44 columns 184
```
