---
icon: network-wired
description: SMB enumeration and exploitation notes for shares, null sessions, RID brute force, PsExec, NetExec, CrackMapExec, SMBMap, and EternalBlue.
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

# SMB - 445

SMB is one of the highest-value services in Windows environments. Check null sessions, shares, signing, RID brute force, readable files, credential reuse, administrative access, and known vulnerabilities such as MS17-010.

## Notes

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>CrackMapExec</strong></td><td>Enumerate hosts, users, shares, credentials, and elevated access.</td><td><a href="crackmapexec-smb-tool.md">crackmapexec-smb-tool.md</a></td></tr><tr><td><strong>NetExec</strong></td><td>Enumerate AD users and find sensitive descriptions.</td><td><a href="netexec-smb-tool.md">netexec-smb-tool.md</a></td></tr><tr><td><strong>rpcclient</strong></td><td>Use null sessions and RPC calls to enumerate users and groups.</td><td><a href="rpcclient-smb-tool.md">rpcclient-smb-tool.md</a></td></tr><tr><td><strong>smbclient</strong></td><td>List and access SMB shares from the command line.</td><td><a href="smbclient-smb-tool.md">smbclient-smb-tool.md</a></td></tr><tr><td><strong>SMBMap</strong></td><td>Review share permissions, list files, and download targets.</td><td><a href="smbmap-smb-tool.md">smbmap-smb-tool.md</a></td></tr><tr><td><strong>SMBServer</strong></td><td>Host a temporary SMB share for file transfer.</td><td><a href="smbserver-smb-tool.md">smbserver-smb-tool.md</a></td></tr><tr><td><strong>PsExec</strong></td><td>Execute commands remotely with credentials or NTLM hashes.</td><td><a href="psexec-smb-tool.md">psexec-smb-tool.md</a></td></tr><tr><td><strong>EternalBlue</strong></td><td>Validate and exploit MS17-010 on vulnerable SMB targets.</td><td><a href="eternalblue-exploitation.md">eternalblue-exploitation.md</a></td></tr></tbody></table>
