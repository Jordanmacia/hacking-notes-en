---
icon: id-card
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

# JSON Web Token (JWT) Attacks

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-check-to-slot" style="color:$primary;">:check-to-slot:</i></h3></td><td><h4>JWT User Pivoting</h4></td><td></td><td><a href="jwt-pivoting-user-pentesting-web.md">jwt-pivoting-user-pentesting-web.md</a></td></tr><tr><td><h3><i class="fa-id-card" style="color:$primary;">:id-card:</i></h3></td><td><h4>JSON (RCE)</h4></td><td></td><td><a href="json-rce-pentesting-web.md">json-rce-pentesting-web.md</a></td></tr></tbody></table>

{% hint style="info" %}
The **JSON Web Tokens** (JWT) are a type de jetwe utilisé in the authentication et the authorization of users sur the applications web. JWT is a norme ouverte (RFC 7519) that définit a format compact et sécurisé to transmettre of informations entre différentes parties de manière fiable. En ce that concerne the phase d'enumeration et d'exploitation of a JWT, cethe se produit lorsthat a attacker is capabthe d'obtenir of informations sur the JWT utilisés in the application, ce that pourrait permettre to the attacker d'exploiter the weaksses in the authentication et the authorization de the application.

/
The exploitation of JWT se produit lorsthat a attacker utilise the informations obtenues lors de the enumeration of the JWT to exploiter the weaksses de the application. Par exemple, si the application web utilise JWT to the authentication, mais ne valide pas properly the signature of the JWT, a attacker pourrait falsifier the jetwe et accéder to the application web comme s'il était a user légitime.
{% endhint %}

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="jwt-pivoting-user-pentesting-web.md">jwt-pivoting-user-pentesting-web.md</a></td></tr><tr><td><a href="json-rce-pentesting-web.md">json-rce-pentesting-web.md</a></td></tr></tbody></table>
