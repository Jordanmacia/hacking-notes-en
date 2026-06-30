---
icon: shield-halved
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Permissions

{% hint style="info" %}
Les **droits incorrectement implémentés** désignent des erreurs dans la configuration ou l'application des permissions d'accès sur un système ou une application. Ces erreurs permettent à des utilisateurs non autorisés d'effectuer des actions qu'ils ne devraient pas pouvoir réaliser, comme accéder à des fichiers sensibles, modifier des données ou exécuter des commandes réservées aux administrateurs. Cela peut résulter d'une mauvaise gestion des rôles, de permissions trop larges, ou de configurations par défaut non sécurisées. Pour éviter ce type de vulnérabilité, il est crucial de suivre le principe du moindre privilège, de régulièrement auditer les permissions, et de restreindre l'accès aux ressources en fonction des besoins réels.
{% endhint %}

Filtrage des fichiers avec la **possibilité d'écriture** du système.

```bash
find / -writable 2>/dev/null
```

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="outil-smart-enumeration-linux-privilege-escalation.md">outil-smart-enumeration-linux-privilege-escalation.md</a></td></tr><tr><td><a href="gestion-des-droits-etc-passwd-linux-privilege-escalation.md">gestion-des-droits-etc-passwd-linux-privilege-escalation.md</a></td></tr></tbody></table>
