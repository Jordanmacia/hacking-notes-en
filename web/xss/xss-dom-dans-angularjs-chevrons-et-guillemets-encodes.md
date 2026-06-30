---
icon: code
---

# XSS DOM dans AngularJS — chevrons et guillemets encodés

### DOM XSS in AngularJS expression with angle brackets and double quotes HTML-encoded

{% embed url="https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-document-write-sink-inside-select-element" %}

Cette activité montre une vulnérabilité DOM XSS dans une expression AngularJS utilisée par la fonctionnalité de recherche. AngularJS analyse les nœuds HTML contenant la directive `ng-app` et permet d’évaluer des expressions à l’intérieur des doubles accolades `{{ }}` — ce qui peut être abusé pour exécuter du JavaScript même lorsque les chevrons `<` et `>` et les guillemets sont encodés côté HTML. L’objectif du lab : injecter une expression AngularJS qui exécute `alert()`.

<figure><img src="../../.gitbook/assets/{036786BD-5996-461F-9BA2-76A16B88C5B8}.png" alt=""><figcaption></figcaption></figure>

* L’analyse du site avec Wappalyzer indique la présence d’AngularJS.
* La ressource “Payloads All The Things” contient des payloads utiles pour ce cas (exemples fournis ci-dessous).

{% embed url="https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/XSS%20Injection/5%20-%20XSS%20in%20Angular.md" %}

Payloads testés

```javascript
{{constructor.constructor('alert(1)')()}}
```

```
{{[].pop.constructor&#40'alert\u00281\u0029'&#41&#40&#41}}
```

<figure><img src="../../.gitbook/assets/{33B844DD-73A1-4A36-B28C-4FA2CD0C6B61}.png" alt=""><figcaption></figcaption></figure>
