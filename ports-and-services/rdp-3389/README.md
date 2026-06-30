---
icon: desktop
description: RDP notes for brute force checks, credential validation, BlueKeep detection, and remote desktop access during penetration tests.
layout:
  description:
    visible: false
---

# RDP - 3389

RDP is mainly useful for credential validation, interactive access, and legacy vulnerability checks. Confirm exposure, test credentials carefully, and check old Windows targets for BlueKeep when applicable.

## Notes

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>BlueKeep</strong></td><td>Check and exploit CVE-2019-0708 on legacy RDP targets.</td><td><a href="bluekeep-exploitation.md">bluekeep-exploitation.md</a></td></tr><tr><td><strong>Brute Force</strong></td><td>Validate RDP credentials with Hydra and connect with xfreerdp.</td><td><a href="rdp-brute-force.md">rdp-brute-force.md</a></td></tr></tbody></table>
