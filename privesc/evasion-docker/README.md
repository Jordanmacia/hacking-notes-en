---
description: >-
  Docker escape privilege escalation notes for default Docker Toolbox credentials, SUID manipulation, password reuse, and SSH key pivoting.
icon: docker
---

# Docker Escape

Docker escape paths abuse container misconfiguration, mounted host resources, default credentials, reused passwords, or excessive container privileges. The objective is to move from the container context to host-level access.

## Methodology

* Identify whether the shell is inside a container and inspect mounts, capabilities, and exposed sockets.
* Check for mounted host paths, SSH keys, reused credentials, and writable SUID binaries.
* Use the least intrusive escape path that proves host access.

## Quick Checks

```bash
id
cat /proc/1/cgroup
mount
ls -la /var/run/docker.sock 2>/dev/null
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Docker Toolbox Default Credentials</h4></td><td>Check Docker Toolbox default credentials that can expose container or host access.</td><td><a href="docker-escape-default-toolbox-credentials-linux-privilege-escalation.md">docker-escape-default-toolbox-credentials-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-id-card" style="color:$primary;">:id-card:</i></h3></td><td><h4>Docker SUID Permission Manipulation</h4></td><td>Abuse writable SUID permissions inside Docker contexts to pivot toward host access.</td><td><a href="docker-escape-manipulation-permissions-suid-linux-privilege-escalation.md">docker-escape-manipulation-permissions-suid-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Docker Password Reuse</h4></td><td>Test reused credentials between containers, users, and host services.</td><td><a href="docker-escape-reutilisation-password-linux-privilege-escalation.md">docker-escape-reutilisation-password-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Docker Escape with SSH Keys</h4></td><td>Recover SSH keys from container-accessible paths and pivot to the host.</td><td><a href="docker-escape-ssh-keys-linux-privilege-escalation.md">docker-escape-ssh-keys-linux-privilege-escalation.md</a></td></tr></tbody></table>
