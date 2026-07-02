---
description: >-
  PowerShell history review notes for finding PSReadLine command history, auditing
  executed commands, and extracting useful Windows post-exploitation clues.
icon: server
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

# View history in PowerShell

> PowerShell history records commands and scripts executed during a PowerShell session. It helps track user activity, audit actions, troubleshoot issues, and reuse previous commands. The history is usually stored in a specific file and can contain sensitive information, including credentials or access methods.

#### **Obtaining password for user "svc/_deploy" by reading PowerShell history**

```bash
type AppData/Roaming/Microsoft/Windows/PowerShell/PSReadline/ConsoleHost_history.txt
```

<figure><img src="../.gitbook/assets/image (1640).png" alt=""><figcaption></figcaption></figure>
