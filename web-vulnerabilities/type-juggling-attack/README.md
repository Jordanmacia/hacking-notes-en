---
icon: code-branch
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

# Attaque de confusion de types

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-code-branch" style="color:$primary;">:code-branch:</i></h3></td><td><h4>Confusion de types - Techniques - Test d'intrusion Web</h4></td><td></td><td><a href="type-juggling-techniques-pentesting-web.md">type-juggling-techniques-pentesting-web.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$primary;">:code-branch:</i></h3></td><td><h4>Confusion de types - md5 et == (Test d'intrusion Web)</h4></td><td></td><td><a href="type-juggling-md5-et-pentesting-web.md">type-juggling-md5-et-pentesting-web.md</a></td></tr><tr><td><h3><i class="fa-code-branch" style="color:$primary;">:code-branch:</i></h3></td><td><h4>Confusion de types - IMF - Test d'intrusion Web</h4></td><td></td><td><a href="type-juggling-imf-pentesting-web.md">type-juggling-imf-pentesting-web.md</a></td></tr></tbody></table>

{% hint style="info" %}
Une **attaque de Type Juggling** consiste à manipuler les données d'entrée d'un programme pour changer le type d'une variable, souvent en exploitant des conversions automatiques de types. Par exemple, en PHP, une chaîne de caractères qui commence par un chiffre est automatiquement interprétée comme un nombre. Un attaquant peut fournir une chaîne comme "00123", qui sera convertie en 123, ce qui peut perturber les comparaisons ou les calculs et entraîner des comportements inattendus si le programme ne valide pas correctement les types de données.
{% endhint %}

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="type-juggling-techniques-pentesting-web.md">type-juggling-techniques-pentesting-web.md</a></td></tr><tr><td><a href="type-juggling-md5-et-pentesting-web.md">type-juggling-md5-et-pentesting-web.md</a></td></tr><tr><td><a href="type-juggling-imf-pentesting-web.md">type-juggling-imf-pentesting-web.md</a></td></tr></tbody></table>
