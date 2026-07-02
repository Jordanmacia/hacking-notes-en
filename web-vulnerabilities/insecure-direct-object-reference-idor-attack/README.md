---
icon: user-lock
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

# Attaque de référence directe non sécurisée (IDOR)

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>Techniques IDOR - Test d'intrusion Web</h4></td><td></td><td><a href="idors-techniques-pentesting-web.md">idors-techniques-pentesting-web.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>IDOR - capture d'URL - Test d'intrusion Web</h4></td><td></td><td><a href="idors-url-snapshot-pentesting-web.md">idors-url-snapshot-pentesting-web.md</a></td></tr><tr><td><h3><i class="fa-shuffle" style="color:$primary;">:shuffle:</i></h3></td><td><h4>Attaque CORS (partage de ressources entre origines)</h4></td><td></td><td><a href="../cross-origin-resource-sharing-cors-attack.md">cross-origin-resource-sharing-cors-attack.md</a></td></tr></tbody></table>

{% hint style="info" %}
Les **Insecure Direct Object References** (IDOR) sont un type de vulnérabilité de sécurité qui survient lorsqu'une application web utilise des credentials internes (comme des numéros ou des noms) pour identifier et accéder à des ressources (comme des fichiers ou des données) sans valider correctement l'autorisation de l'utilisateur pour y accéder. Par exemple, si une application web utilise un identifiant numérique pour identifier un enregistrement dans une base de données, un attaquant peut tenter de deviner cet identifiant et accéder aux enregistrements sans l'autorisation appropriée. Cela peut permettre aux attaquants d'accéder à des informations confidentielles, de modifier des données, de créer des comptes d'utilisateur non autorisés et d'effectuer d'autres actions malveillantes.
{% endhint %}

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="idors-techniques-pentesting-web.md">idors-techniques-pentesting-web.md</a></td></tr><tr><td><a href="idors-url-snapshot-pentesting-web.md">idors-url-snapshot-pentesting-web.md</a></td></tr></tbody></table>
