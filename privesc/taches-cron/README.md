---
description: >-
  Cron job privilege escalation notes for writable scripts, recurring root tasks, pspy64, Logstash jobs, and ImageMagick abuse.
icon: clock
---

# Cron Jobs

Cron jobs create privilege escalation paths when recurring root tasks execute writable scripts, unsafe relative paths, or vulnerable processors. The key is to prove that a low-privileged user controls something that a privileged scheduled task will run.

## Methodology

* Review system crontabs, cron directories, timers, and writable scripts.
* Use pspy64 to observe short-lived processes without root.
* Check whether the job uses unsafe PATH values, writable files, or attacker-controlled input directories.

## Quick Checks

```bash
cat /etc/crontab
ls -la /etc/cron.*
systemctl list-timers --all
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-eye" style="color:$primary;">:eye:</i></h3></td><td><h4>pspy64 Cron Enumeration</h4></td><td>Monitor cron jobs and short-lived root processes without root access.</td><td><a href="outil-pspy64-linux-privilege-escalation.md">outil-pspy64-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-image" style="color:$primary;">:image:</i></h3></td><td><h4>ImageMagick Cron Abuse</h4></td><td>Hijack scheduled ImageMagick processing with controlled input files.</td><td><a href="taches-cron-exploitation-dimagemagick.md">taches-cron-exploitation-dimagemagick.md</a></td></tr><tr><td><h3><i class="fa-clock" style="color:$primary;">:clock:</i></h3></td><td><h4>Logstash Cron Abuse</h4></td><td>Abuse Logstash tasks and writable pipelines executed by cron.</td><td><a href="taches-cron-logstash-linux-privilege-escalation.md">taches-cron-logstash-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-file-code" style="color:$primary;">:file-code:</i></h3></td><td><h4>Modified Bash Script Cron Job</h4></td><td>Replace or modify writable bash scripts executed by root cron jobs.</td><td><a href="taches-cron-script-modifie-bash-linux-privilege-escalation.md">taches-cron-script-modifie-bash-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-python" style="color:$primary;">:python:</i></h3></td><td><h4>Modified Python Script Cron Job</h4></td><td>Modify writable Python scripts executed by root cron jobs.</td><td><a href="taches-cron-script-modifie-python-linux-privilege-escalation.md">taches-cron-script-modifie-python-linux-privilege-escalation.md</a></td></tr></tbody></table>
