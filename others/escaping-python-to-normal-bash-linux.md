---
description: >-
  Offensive security notes for Switching from Python to normal Bash - Linux,
  with practical commands, exploitation workflow, validation steps, and
  pentesting context.
icon: python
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

# Switching from Python to normal Bash - Linux

We now have access to the server as you use `daniel` with a pass-through mot associated with the database (for example, **drupal4hawk**). Voice the command to connect:

```bash
ssh daniel@10.10.10.182
```

Password: **drupal4hawk**

Once logged in, we are directly in a Python interpreter.

<figure><img src="../.gitbook/assets/image (865).png" alt=""><figcaption></figcaption></figure>

To return to a normal Bash shell, we can use Python's `os` module to execute a Bash command. Here are the steps:

1.  Importer le module `os` :

    ```python
    import os
    ```
2. Run a Bash shell:

    ```python
    os.system('/bin/bash')
    ```

This will allow you to access a normal Bash shell from the Python interpreter.

<figure><img src="../.gitbook/assets/image (866).png" alt=""><figcaption></figcaption></figure>
