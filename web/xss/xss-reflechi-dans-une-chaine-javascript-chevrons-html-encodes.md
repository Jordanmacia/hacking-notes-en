---
icon: code
---

# XSS réfléchi dans une chaîne JavaScript (chevrons HTML encodés)

### Reflected XSS into a JavaScript string with angle brackets HTML encoded

{% embed url="https://portswigger.net/web-security/cross-site-scripting/contexts/lab-javascript-string-angle-brackets-html-encoded" %}

Ce laboratoire contient une vulnérabilité de type XSS réfléchi dans le mécanisme de suivi des requêtes de recherche : les chevrons (`<` et `>`) sont encodés en HTML, mais la valeur reflétée est insérée à l’intérieur d’une **chaîne JavaScript**. L’objectif est de sortir de cette chaîne JS et d’appeler `alert()`.

**Extrait pertinent du code observé**

{% code overflow="wrap" %}
```javascript
var searchTerms = 'hello';
   document.write('<img src="/resources/images/tracker.gif?searchTerms='+encodeURIComponent(searchTerms)+'">');
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{F4D7F7B2-0557-41E0-A2B0-85CCD872B93F}.png" alt=""><figcaption></figcaption></figure>

La valeur de recherche (`searchTerms`) est concaténée dans une instruction `document.write` à l’intérieur d’une chaîne HTML construite par du JavaScript. En injectant une apostrophe (`'`) dans la valeur, on peut fermer la chaîne JavaScript en cours et exécuter du code arbitraire.

```javascript
hello'
```

<figure><img src="../../.gitbook/assets/{4C4E6FD2-56BF-4B1F-A489-67C396363992}.png" alt=""><figcaption></figcaption></figure>

En envoyant la chaîne suivante comme valeur de recherche, on ferme la chaîne, on exécute `alert(0)` puis on referme :

```javascript
hello' ; alert(0);'
```

<figure><img src="../../.gitbook/assets/{0F4D322D-7C96-4F38-AC0A-BDA64E513A17}.png" alt=""><figcaption></figcaption></figure>
