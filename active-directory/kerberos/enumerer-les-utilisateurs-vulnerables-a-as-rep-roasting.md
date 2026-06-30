---
icon: ticket
---

# Énumérer les utilisateurs vulnérables à AS-REP Roasting

### Avec PowerView

Pour trouver les utilisateurs qui ne nécessitent pas de préauthentification Kerberos :

{% code overflow="wrap" %}
```powershell
Get-DomainUser -PreauthNotRequired
```
{% endcode %}

Ces utilisateurs possèdent l’attribut `userAccountControl` configuré avec l’option :

```
DONT_REQ_PREAUTH
```

<figure><img src="../../.gitbook/assets/{178E5BDD-629C-4361-BCD7-3A770B201F39}.png" alt=""><figcaption></figcaption></figure>

### Exemple dans le lab

Dans ton lab, un utilisateur vulnérable est :

```bash
Bobette.Lauryn@whoami.local
```

Pour rendre le crack plus rapide dans le lab, son mot de passe est modifié en :

```bash
Password$
```
