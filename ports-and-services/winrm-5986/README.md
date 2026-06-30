---
icon: windows
description: WinRM notes for Evil-WinRM access, brute force testing, Pass-the-Hash, certificate authentication, and remote PowerShell administration.
layout:
  description:
    visible: false
---

# WinRM - 5986

WinRM is a common remote administration path after credentials, hashes, or client certificates are recovered. Validate access with Evil-WinRM and prioritize Pass-the-Hash or certificate-based login when available.

## Notes

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Credentials</strong></td><td>Connect with Evil-WinRM using passwords or NTLM hashes.</td><td><a href="evil-winrm-credentials.md">evil-winrm-credentials.md</a></td></tr><tr><td><strong>OpenSSL</strong></td><td>Extract certificates and private keys from PFX files for WinRM login.</td><td><a href="evil-winrm-openssl.md">evil-winrm-openssl.md</a></td></tr><tr><td><strong>Brute Force</strong></td><td>Test WinRM authentication with CrackMapExec and Metasploit.</td><td><a href="evil-winrm-brute-force.md">evil-winrm-brute-force.md</a></td></tr></tbody></table>
