---
icon: ticket
description: Kerberos enumeration notes for AS-REP roasting, Kerberoasting, user discovery, and Active Directory authentication attacks.
layout:
  description:
    visible: false
---

# Kerberos - 88

Kerberos is central to Active Directory attack paths. Focus on valid user discovery, AS-REP roasting, Kerberoasting, SPN-backed service accounts, and offline cracking of recovered ticket material.

## Notes

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>GetUserSPNs</strong></td><td>Request TGS tickets for Kerberoasting.</td><td><a href="getuserspns-tool.md">getuserspns-tool.md</a></td></tr><tr><td><strong>GetNPUsers</strong></td><td>Find AS-REP roastable accounts without pre-authentication.</td><td><a href="impacket-getnpusers-tool.md">impacket-getnpusers-tool.md</a></td></tr><tr><td><strong>Kerbrute</strong></td><td>Enumerate valid domain users through Kerberos responses.</td><td><a href="kerbrute-tool.md">kerbrute-tool.md</a></td></tr></tbody></table>
