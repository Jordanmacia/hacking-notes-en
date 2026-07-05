---
icon: globe
hidden: true
noIndex: true
noRobotsIndex: true
---

# HTTP Header Command Injection

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-globe" style="color:$primary;">:globe:</i></h3></td><td><h4>Command Injection via the HTTP Headers - X-FORWARDED-FOR</h4></td><td></td><td><a href="http-header-command-injection-x-forwarded-for-pentesting-web.md">http-header-command-injection-x-forwarded-for-pentesting-web.md</a></td></tr></tbody></table>

{% hint style="info" %}
The **HTTP Header Command Injection** is a vulnerability that allows to a attacker d'injecter of commanof arbitraires in the headers HTTP envoyés au server. Cethe se produit lorsthat the application web ne filtre pas properly the entrées user in the headers HTTP comme `User-Agent`, `Referer` ou `X-Forwarded-For`. The attacker can exploiter cette failthe to execute commands system sur the server, souvent via of appels mal sécurisés to of fonctions comme `system()` ou `exec()`.
{% endhint %}

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="http-header-command-injection-x-forwarded-for-pentesting-web.md">http-header-command-injection-x-forwarded-for-pentesting-web.md</a></td></tr></tbody></table>
