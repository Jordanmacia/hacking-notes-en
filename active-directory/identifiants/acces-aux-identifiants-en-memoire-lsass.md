---
icon: key
---

# Accès aux identifiants en mémoire : LSASS

### Qu’est-ce que LSASS ?

**LSASS**, ou **Local Security Authority Subsystem Service**, est un processus critique de Windows.

Son processus est :

```bash
lsass.exe
```

LSASS gère notamment :

* l’authentification locale ;
* les sessions utilisateur ;
* les tokens ;
* certaines informations d’identification ;
* les secrets nécessaires aux mécanismes d’authentification.

### Pourquoi LSASS est sensible

Si un attaquant obtient des privilèges administrateur sur une machine, il peut tenter d’accéder à la mémoire de LSASS.

Dans un lab, cela permet de comprendre quels types d’informations peuvent être présents en mémoire.

Selon la configuration, on peut y retrouver :

* des hashes NTLM ;
* des tickets Kerberos ;
* des informations de sessions ;
* des identifiants mis en cache ;
* des traces de connexions précédentes.
