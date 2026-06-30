---
icon: network-wired
---

# NetExec (outil SMB)

{% hint style="info" %}
**NetExec** est un outil de post-exploitation utilisé principalement dans les tests d'intrusion. Il permet d'exécuter des commandes à distance sur des machines Windows via les sessions SMB ou WinRM. NetExec est souvent utilisé pour automatiser l'exécution de scripts ou de commandes dans des environnements où l'accès administratif est déjà obtenu.
{% endhint %}

### Énumération Description

On utilise l'outil NetExec pour **énumérer davantage d'informations sur les utilisateurs de l'Active Directory (AD)**. Dans ce cas, nous avons trouvé un mot de passe dans une description.

```bash
netexec smb 10.10.11.35 -u 'michael.wrightson' -p 'Cicada$M6Corpb*@Lp#nZp!8' --users
```

<figure><img src="../../.gitbook/assets/{B3D3F99E-A22B-4BC1-8C00-C79341B106DC}.png" alt=""><figcaption></figcaption></figure>
