---
icon: ticket
---

# Création d’un compte de service pour le laboratoire

### Création du SPN

Dans ton lab, on crée un utilisateur de service :

```bash
MailSrv
```

Puis on lui associe un SPN :

{% code overflow="wrap" %}
```bash
setspn -S MailSrv/MS01.corp.local MailSrv
```
{% endcode %}

### Vérifier le SPN

Avec PowerView :

```bash
Get-NetUser -Identity MailSrv | select serviceprincipalname
```

Résultat :

> MailSrv/MS01.corp.local

### Énumérer tous les utilisateurs avec SPN

{% code overflow="wrap" %}
```bash
Get-NetUser -SPN
```
{% endcode %}

Cette commande retourne les utilisateurs possédant un SPN, donc potentiellement kerberoastables.

<figure><img src="../../.gitbook/assets/{5C21CEC0-80B0-412A-8A08-04681A90176B}.png" alt=""><figcaption></figcaption></figure>
