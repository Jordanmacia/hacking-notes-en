---
icon: database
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

# Attaque par oracle de padding

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>Padding Oracle - Techniques - Test d'intrusion Web</h4></td><td></td><td><a href="padding-oracle-techniques-pentesting-web.md">padding-oracle-techniques-pentesting-web.md</a></td></tr></tbody></table>

{% hint style="info" %}
Le **Padding Oracle Attack** cible les systèmes de chiffrement par bloc, comme **CBC**, qui ajoutent un padding pour rendre la taille des données compatible avec la taille du bloc. Si l'implémentation du déchiffrement ne gère pas correctement les erreurs liées au padding, un attaquant peut exploiter cette faille. En envoyant des textes chiffrés modifiés et en observant les erreurs de padding (valides ou invalides), l'attaquant peut petit à petit déduire le texte en clair sans avoir accès à la clé de chiffrement.
{% endhint %}

<div data-full-width="false"><figure><img src="../../.gitbook/assets/Pasted image 20230926231415.png" alt=""><figcaption></figcaption></figure></div>

<table><thead><tr><th data-type="content-ref"></th><th data-hidden data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="padding-oracle-techniques-pentesting-web.md">padding-oracle-techniques-pentesting-web.md</a></td><td><a href="padding-oracle-techniques-pentesting-web.md">padding-oracle-techniques-pentesting-web.md</a></td></tr></tbody></table>
