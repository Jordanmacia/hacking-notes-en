---
icon: shield-halved
---

# Affichage lisible des ACL

Pour afficher les ACL avec les noms traduits :

{% code overflow="wrap" %}
```powershell
Get-DomainObjectAcl -Identity "Admins. del dominio" | select @{name="Name";expression={Convert-SidToName $_.SecurityIdentifier}},AceType,ActiveDirectoryRights | fl
```
{% endcode %}

Cette commande permet d’afficher :

* le nom du principal ;
* le type d’ACE ;
* les droits Active Directory associés.

<figure><img src="../../.gitbook/assets/image (3250).png" alt=""><figcaption></figcaption></figure>
