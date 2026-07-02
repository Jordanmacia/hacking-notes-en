---
description: >-
  Active Directory ACL abuse notes covering security descriptors, DACL, SACL, ACE, dangerous rights, BloodHound paths, DCSync, and password spraying.
icon: shield-halved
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

# ACL and Permission Abuse

Practical notes for understanding Active Directory permissions, identifying dangerous ACLs, and exploiting misconfigured rights in a controlled lab.

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-book-open" style="color:$primary;">:book-open:</i></h3></td><td><h4>Security Descriptors</h4></td><td>Understand how AD stores object ownership, permissions, and audit settings.</td><td><a href="security-descriptors-introduction.md">security-descriptors-introduction.md</a></td></tr><tr><td><h3><i class="fa-shield" style="color:$primary;">:shield:</i></h3></td><td><h4>What Is an ACL?</h4></td><td>ACL basics and where permissions are visible in AD tools.</td><td><a href="what-is-an-acl.md">what-is-an-acl.md</a></td></tr><tr><td><h3><i class="fa-list-checks" style="color:$primary;">:list-checks:</i></h3></td><td><h4>Permissions and ACEs</h4></td><td>Permission entries, auditing, and how access decisions are made.</td><td><a href="permissions-audit-and-permission-entries.md">permissions-audit-and-permission-entries.md</a></td></tr><tr><td><h3><i class="fa-split" style="color:$primary;">:split:</i></h3></td><td><h4>ACL, DACL, SACL, ACE</h4></td><td>Clear differences between core permission concepts.</td><td><a href="difference-between-acl-dacl-sacl-and-ace.md">difference-between-acl-dacl-sacl-and-ace.md</a></td></tr><tr><td><h3><i class="fa-flask" style="color:$primary;">:flask:</i></h3></td><td><h4>VulnAD Lab</h4></td><td>Create a vulnerable AD environment for ACL abuse practice.</td><td><a href="vulnerable-environment-with-vulnad.md">vulnerable-environment-with-vulnad.md</a></td></tr><tr><td><h3><i class="fa-search" style="color:$primary;">:search:</i></h3></td><td><h4>Vulnerable ACLs</h4></td><td>Identify weak object permissions and abuse candidates.</td><td><a href="vulnerable-acl-identification.md">vulnerable-acl-identification.md</a></td></tr><tr><td><h3><i class="fa-fingerprint" style="color:$primary;">:fingerprint:</i></h3></td><td><h4>SID Conversion</h4></td><td>Convert SIDs into readable domain names.</td><td><a href="sid-to-name-conversion.md">sid-to-name-conversion.md</a></td></tr><tr><td><h3><i class="fa-eye" style="color:$primary;">:eye:</i></h3></td><td><h4>Readable ACL Output</h4></td><td>Display ACLs in a format that is easier to analyze.</td><td><a href="readable-acl-display.md">readable-acl-display.md</a></td></tr><tr><td><h3><i class="fa-triangle-alert" style="color:$primary;">:triangle-alert:</i></h3></td><td><h4>Sensitive Rights</h4></td><td>Identify rights such as GenericAll, WriteDacl, WriteOwner, and DCSync permissions.</td><td><a href="sensitive-rights-to-identify.md">sensitive-rights-to-identify.md</a></td></tr><tr><td><h3><i class="fa-scan-search" style="color:$primary;">:scan-search:</i></h3></td><td><h4>Invoke-ACLScanner</h4></td><td>Scan domain ACLs with PowerView tooling.</td><td><a href="acl-scan-with-invoke-aclscanner.md">acl-scan-with-invoke-aclscanner.md</a></td></tr><tr><td><h3><i class="fa-chart-network" style="color:$primary;">:chart-network:</i></h3></td><td><h4>BloodHound Analysis</h4></td><td>Use BloodHound to visualize privilege paths caused by ACLs.</td><td><a href="bloodhound-analysis.md">bloodhound-analysis.md</a></td></tr><tr><td><h3><i class="fa-database-zap" style="color:$primary;">:database-zap:</i></h3></td><td><h4>DCSync Exploitation</h4></td><td>Abuse replication rights to dump domain secrets.</td><td><a href="dcsync-exploitation.md">dcsync-exploitation.md</a></td></tr><tr><td><h3><i class="fa-sprout" style="color:$primary;">:sprout:</i></h3></td><td><h4>Password Spraying</h4></td><td>Controlled password spraying against domain users.</td><td><a href="password-spraying.md">password-spraying.md</a></td></tr></tbody></table>
