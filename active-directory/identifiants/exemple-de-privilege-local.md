---
icon: key
---

# Exemple de privilège local

### Ajouter un utilisateur du domaine au groupe Administrateurs local

Dans le lab, on peut ajouter `user1` au groupe local des administrateurs :

```bash
net localgroup administradores whoami\user1 /add
```

Selon la langue du système, le groupe peut s’appeler :

```bash
Administrateurs
Administradores
Administrators
```

Cette étape permet à `user1` d’obtenir des privilèges locaux sur la machine.

### Objectif

Avec des privilèges administrateur locaux, un utilisateur peut accéder à davantage d’informations sensibles sur le poste.

Cela inclut potentiellement :

* les processus protégés ;
* les fichiers système ;
* certaines zones du registre ;
* les sessions en mémoire ;
* les secrets locaux.
