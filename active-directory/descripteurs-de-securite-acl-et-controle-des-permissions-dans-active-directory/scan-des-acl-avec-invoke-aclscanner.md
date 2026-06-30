---
icon: shield-halved
---

# Scan des ACL avec Invoke-ACLScanner

`Invoke-ACLScanner` permet d’identifier les ACL intéressantes ou non standards dans Active Directory.

On lance le scan avec :

{% code overflow="wrap" %}
```powershell
Invoke-ACLScanner -ResolveGUIDs | select IdentiyReferenceName, ObjectDN, ActiveDirectoryRights | fl
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3251).png" alt=""><figcaption></figcaption></figure>
