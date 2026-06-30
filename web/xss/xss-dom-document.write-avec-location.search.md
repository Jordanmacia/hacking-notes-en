---
icon: code
---

# XSS DOM — document.write avec location.search

### DOM XSS in document.write sink using source location.search

{% embed url="https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-document-write-sink" %}

Ce laboratoire contient une vulnérabilité XSS côté DOM dans la fonctionnalité de suivi des requêtes de recherche. La page utilise `document.write` pour écrire dans le DOM des données provenant de `location.search`, que l’on peut contrôler via l’URL.

**Description de la vulnérabilité**\
`document.write` est appelé avec la chaîne issue de `location.search` sans assainissement. Comme l’input provient directement de l’URL, un attaquant peut injecter du HTML/JS dans la page en manipulant `location.search`.

<figure><img src="../../.gitbook/assets/{71C2914B-1181-4283-97D9-BE369005ECA2}.png" alt=""><figcaption></figcaption></figure>

**Objectif pour la résolution**\
Effectuer une attaque XSS côté DOM qui appelle la fonction `alert()` lorsque la page est chargée.

**Observations / indices**\
Le code génère quelque chose ressemblant à une balise `<img>` contenant un paramètre `searchTerms` entre guillemets, par exemple :

```html
<img src="/resources/images/tracker.gif?searchTerms=Jordan">
```

<figure><img src="../../.gitbook/assets/{D88B1544-A14A-483D-843A-87C3D304FE97}.png" alt=""><figcaption></figcaption></figure>

Si l’on ferme la balise `<img>` et les guillemets, il devient possible d’insérer du contenu HTML/JS arbitraire.

**Exemples de payloads testés (fournis)**\
Fermer la balise et injecter du HTML :

```html
"><h1>hack</h1>
```

<figure><img src="../../.gitbook/assets/{69F16E73-C94E-482E-B6AE-BAC849952B9E}.png" alt=""><figcaption></figcaption></figure>

Fermer la balise et injecter du script pour déclencher `alert` :

```javascript
"><script>alert("xss")</script>
```

<figure><img src="../../.gitbook/assets/{6656AD8C-DF1B-4935-AE99-1203574875DC}.png" alt=""><figcaption></figcaption></figure>
