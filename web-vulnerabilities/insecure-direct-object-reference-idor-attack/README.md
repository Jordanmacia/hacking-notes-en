---
icon: user-lock
hidden: true
noIndex: true
noRobotsIndex: true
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

# Insecure Direct Object Reference (IDOR)

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>Techniques IDOR</h4></td><td></td><td><a href="idors-techniques-pentesting-web.md">idors-techniques-pentesting-web.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>IDOR - URL Snapshot</h4></td><td></td><td><a href="idors-url-snapshot-pentesting-web.md">idors-url-snapshot-pentesting-web.md</a></td></tr><tr><td><h3><i class="fa-shuffle" style="color:$primary;">:shuffle:</i></h3></td><td><h4>Attack CORS (partage de ressources entre origins)</h4></td><td></td><td><a href="../cross-origin-resource-sharing-cors-attack.md">cross-origin-resource-sharing-cors-attack.md</a></td></tr></tbody></table>

{% hint style="info" %}
The **Insecure Direct Object References** (IDOR) are a type de vulnerability de security that survient lorsqu'a application web utilise of credentials internes (comme of numéros ou of noms) to identifier et accéder to of ressources (comme of fithe ou of data) sans valider properly the authorization de the user to y accéder. Par exemple, si a application web utilise a identifiant numérithat to identifier a enregistrement in a base de data, a attacker can tenter de deviner cet identifiant et accéder aux enregistrements sans the authorization appropriée. This can permettre aux attackers d'accéder to of confidential information, de modifier of data, de créer of comptes d'user unauthorizeds et d'effectuer other actions malveillantes.
{% endhint %}

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="idors-techniques-pentesting-web.md">idors-techniques-pentesting-web.md</a></td></tr><tr><td><a href="idors-url-snapshot-pentesting-web.md">idors-url-snapshot-pentesting-web.md</a></td></tr></tbody></table>
