---
icon: key
---

# Identifiants de domaine mis en cache : MSCache

### Principe

Windows peut stocker des informations d’identification de domaine en cache.

Cela permet à un utilisateur de se connecter à une machine même si le contrôleur de domaine n’est pas joignable.

Ce mécanisme est appelé :

```
MSCache
```

ou plus précisément :

```
MSCache v2
```

### Pourquoi c’est important

Si un utilisateur du domaine s’est déjà connecté à une machine, Windows peut conserver un hash spécifique permettant l’authentification hors ligne.

Dans un scénario de compromission locale, ces informations peuvent devenir sensibles.
