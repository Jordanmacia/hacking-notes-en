---
icon: shield-halved
---

# Conversion des SID en noms lisibles

Un **SID**, ou **Security Identifier**, est un identifiant unique utilisé par Windows pour représenter un utilisateur, un groupe ou un principal de sécurité.

Exemple :

```bash
S-1-5-21-3587670147-487768648-1292400310-512
```

Pour convertir ce SID en nom lisible :

{% code overflow="wrap" %}
```bash
Convert-SidToName S-1-5-21-3587670147-487768648-1292400310-512
```
{% endcode %}

* WHOAMI\Admins. del dominio

Résultat

{% code overflow="wrap" %}
```bash
Convert-SidToName S-1-5-18
```
{% endcode %}

Autres exemples :

{% code overflow="wrap" %}
```bash
Convert-SidToName S-1-5-21-3587670147-487768648-1292400310-519
```
{% endcode %}

Résultat :

* WHOAMI\Administradores de empresas
