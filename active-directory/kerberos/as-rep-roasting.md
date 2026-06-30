---
icon: ticket
---

# AS-REP Roasting

### Principe

L’**AS-REP Roasting** est une technique visant les comptes Active Directory configurés avec l’option :

```bash
Do not require Kerberos preauthentication
```

La réponse contient une donnée chiffrée avec une clé dérivée du mot de passe de l’utilisateur.

Cette donnée peut ensuite être attaquée hors ligne avec un outil comme John the Ripper ou Hashcat.

### Schéma simplifié

{% code overflow="wrap" %}
```bash
Attaquant
   │
   ├── AS-REQ vers le KDC
   │
   └── AS-REP chiffré avec une clé liée au mot de passe utilisateur
                    │
                    └── Crack hors ligne
```
{% endcode %}

### Pourquoi c’est dangereux

Cette attaque est dangereuse car :

* elle ne nécessite pas forcément d’identifiants valides ;
* elle peut être réalisée à distance contre le KDC ;
* le crack se fait hors ligne ;
* elle dépend fortement de la robustesse du mot de passe de l’utilisateur.
