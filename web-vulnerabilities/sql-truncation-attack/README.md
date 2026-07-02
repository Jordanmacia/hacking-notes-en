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

# Attaque de troncature SQL

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>Troncature SQL - inscription - Test d'intrusion Web</h4></td><td></td><td><a href="sql-truncation-registration-pentesting-web.md">sql-truncation-registration-pentesting-web.md</a></td></tr></tbody></table>

{% hint style="info" %}
L'attaque de **SQL Truncation**, également connue sous le nom de troncation SQL, est une technique d'attaque dans laquelle un attaquant tente de tronquer ou couper une requête SQL pour effectuer des actions malveillantes dans une base de données. Un exemple courant de ce type d'attaque est lorsqu'une application Web a un champ de saisie qui limite la longueur des données, telles que l'adresse e-mail, et ne valide pas correctement les données d'entrée. Cette attaque fonctionnera dans les cas où l'application Web ne valide pas correctement les données d'entrée et coupe ou tronque la requête SQL au lieu d'afficher un message d'erreur. Par conséquent, l'attaquant peut exploiter cette faiblesse pour effectuer des actions malveillantes dans la base de données, telles que la modification ou la suppression de données, l'accès à des informations confidentielles ou la prise de contrôle d'un compte utilisateur.
{% endhint %}

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="sql-truncation-registration-pentesting-web.md">sql-truncation-registration-pentesting-web.md</a></td></tr></tbody></table>
