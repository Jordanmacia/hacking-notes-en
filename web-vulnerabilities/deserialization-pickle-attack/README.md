---
icon: python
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

# Attaque de désérialisation Pickle

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-box-open" style="color:$primary;">:box-open:</i></h3></td><td><h4>DES-Pickle RCE - Test d'intrusion Web</h4></td><td></td><td><a href="des-pickle-rce-pentesting-web.md">des-pickle-rce-pentesting-web.md</a></td></tr></tbody></table>

{% hint style="info" %}
Une attaque de **désérialisation Pickle** (DES-Pickle) est un type de vulnérabilité qui peut se produire dans des applications Python utilisant la bibliothèque Pickle pour sérialiser et désérialiser des objets. La vulnérabilité survient lorsque un attaquant est capable de contrôler l'entrée Pickle qui est transmise à une fonction de désérialisation dans l'application. Si le code de l'application ne valide pas correctement l'entrée Pickle, cela peut permettre à un attaquant d'injecter du code malveillant dans l'objet désérialisé. Une fois que l'objet a été désérialisé, le code malveillant peut être exécuté dans le contexte de l'application, ce qui peut permettre à l'attaquant de prendre le contrôle du système, d'accéder à des données sensibles, voire d'exécuter du code à distance.
{% endhint %}

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="des-pickle-rce-pentesting-web.md">des-pickle-rce-pentesting-web.md</a></td></tr></tbody></table>
