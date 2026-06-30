---
icon: ticket
---

# Fonctionnement général de Kerberos

### Étape 1 — AS-REQ

Lorsqu’un utilisateur se connecte, son client envoie une requête au KDC :

```bash
AS-REQ
```

Cette requête correspond à la demande d’authentification initiale.

### Étape 2 — AS-REP

Si l’authentification est valide, le KDC renvoie une réponse :

```bash
AS-REP
```

Cette réponse contient notamment un **TGT**, ou **Ticket Granting Ticket**.

Le TGT peut être vu comme un ticket général permettant ensuite de demander des tickets de service.

### Étape 3 — TGS-REQ

Quand l’utilisateur veut accéder à une ressource, par exemple un partage réseau, il présente son TGT au KDC.

Le client envoie alors :

```bash
TGS-REQ
```

Cette requête demande un ticket pour un service spécifique.

### Étape 4 — TGS-REP

Le KDC vérifie le TGT et renvoie un ticket de service :

```bash
TGS-REP
```

Ce ticket est spécifique au service demandé.

### Étape 5 — Accès à la ressource

Le client présente le ticket de service au serveur cible.

Par exemple, pour accéder à :

```bash
\\WS01\C$
```

Le client présente un ticket de service au serveur `WS01`.

Si le ticket est valide mais que l’utilisateur n’a pas les permissions nécessaires sur le partage, l’authentification peut réussir mais l’accès SMB sera refusé.
