---
icon: folder-tree
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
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

# Élévation des shells non interactifs Linux

#### Une fois que vous avez accès au serveur Linux, voici les commandes à effectuer pour le traitement en terminal, Cela permettra de travailler de manière beaucoup plus efficace et surtout plus confortable:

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
