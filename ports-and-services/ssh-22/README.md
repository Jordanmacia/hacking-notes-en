---
icon: terminal
description: SSH enumeration notes for brute force testing, user enumeration, key-based access, and credential validation.
layout:
  description:
    visible: false
---

# SSH - 22

SSH is usually a validation and access service: test credentials carefully, check legacy user enumeration issues, and use key-based access when a writable `authorized_keys` path is available.

## Notes

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Brute Force</strong></td><td>Validate SSH credentials with Hydra.</td><td><a href="ssh-brute-force-attack.md">ssh-brute-force-attack.md</a></td></tr><tr><td><strong>User Enumeration</strong></td><td>Check legacy OpenSSH user enumeration behavior.</td><td><a href="ssh-user-enumeration-less-than-7.7-attack.md">ssh-user-enumeration-less-than-7.7-attack.md</a></td></tr><tr><td><strong>Key Access</strong></td><td>Add an SSH public key to authorized_keys when write access exists.</td><td><a href="ssh-id-rsa-key-creation.md">ssh-id-rsa-key-creation.md</a></td></tr></tbody></table>


<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Brute Force</strong></td><td>Validate SSH credentials with Hydra.</td><td><a href="ssh-brute-force-attack.md">ssh-brute-force-attack.md</a></td></tr><tr><td><strong>User Enumeration</strong></td><td>Check legacy OpenSSH user enumeration behavior.</td><td><a href="ssh-user-enumeration-less-than-7.7-attack.md">ssh-user-enumeration-less-than-7.7-attack.md</a></td></tr><tr><td><strong>Key Access</strong></td><td>Add an SSH public key to authorized_keys when write access exists.</td><td><a href="ssh-id-rsa-key-creation.md">ssh-id-rsa-key-creation.md</a></td></tr></tbody></table>
