---
icon: globe
---

# Injection de commandes via en-tête HTTP

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>Injection de commandes via les en-têtes HTTP - X-FORWARDED-FOR - Test d'intrusion Web</h4></td><td></td><td><a href="http-header-command-injection-x-forwarded-for-pentesting-web.md">http-header-command-injection-x-forwarded-for-pentesting-web.md</a></td></tr></tbody></table>

{% hint style="info" %}
L'**HTTP Header Command Injection** est une vulnérabilité qui permet à un attaquant d'injecter des commandes arbitraires dans les en-têtes HTTP envoyés au serveur. Cela se produit lorsque l'application web ne filtre pas correctement les entrées utilisateur dans les en-têtes HTTP comme `User-Agent`, `Referer` ou `X-Forwarded-For`. L'attaquant peut exploiter cette faille pour exécuter des commandes système sur le serveur, souvent via des appels mal sécurisés à des fonctions comme `system()` ou `exec()`.
{% endhint %}

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="http-header-command-injection-x-forwarded-for-pentesting-web.md">http-header-command-injection-x-forwarded-for-pentesting-web.md</a></td></tr></tbody></table>
