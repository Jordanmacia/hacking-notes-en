---
icon: network-wired
---

# NetExec (SMB tool)

{% hint style="info" %}
**NetExec** is a post-exploitation tool used primarily in penetration testing. It allows remote commands to be executed on Windows machines via SMB or WinRM sessions. NetExec is often used to automate the execution of scripts or commands in environments where administrative access is already granted.
{% endhint %}

### Enumeration Description

The NetExec tool is used to **enumerate more information about Active Directory (AD) users**. In this case, we found a password in a description.

```bash
netexec smb 10.10.11.35 -u 'michael.wrightson' -p 'Cicada$M6Corpb*@Lp#nZp!8' --users
```

<figure><img src="../../.gitbook/assets/{B3D3F99E-A22B-4BC1-8C00-C79341B106DC}.png" alt=""><figcaption></figcaption></figure>
