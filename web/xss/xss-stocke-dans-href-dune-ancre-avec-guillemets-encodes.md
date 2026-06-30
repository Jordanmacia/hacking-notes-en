---
icon: code
---

# XSS stocké dans href d'une ancre avec guillemets encodés

### Stored XSS into anchor href attribute with double quotes HTML-encoded

{% embed url="https://portswigger.net/web-security/cross-site-scripting/contexts/lab-href-attribute-double-quotes-html-encoded" %}

Ce laboratoire contient une vulnérabilité XSS stockée dans la fonctionnalité de commentaires. Les guillemets doubles dans l'attribut `href` sont HTML-encodés ("), ce qui affecte la manière d'injecter la charge utile.

Un commentaire enregistré peut contrôler l'attribut `href` du nom de l'auteur dans la section des commentaires ; l'attribut est rendu en tant qu'ancre (`<a href="...">`) et les guillemets doubles sont encodés, mais l'URI de l'ancre reste exploitable.

<figure><img src="../../.gitbook/assets/{A69FED61-6A73-40EA-9542-A5251320CB15}.png" alt=""><figcaption></figcaption></figure>

Soumettre un commentaire de façon à ce que, lorsque le nom de l'auteur est cliqué, un `alert()` s'exécute dans le navigateur du visiteur.

Utiliser un URI JavaScript dans le `href` du commentaire, par exemple

```javascript
javascript:alert(document.cookie)
```

<figure><img src="../../.gitbook/assets/{AA7246A7-E75D-4FAF-B5C5-066833D26D20}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{534A1E11-FCCD-4E87-9691-C965D601782F}.png" alt=""><figcaption></figcaption></figure>
