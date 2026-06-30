---
icon: code
---

# XSS réfléchi dans un attribut avec les chevrons encodés

### Reflected XSS into attribute with angle brackets HTML-encoded

{% embed url="https://portswigger.net/web-security/cross-site-scripting/contexts/lab-attribute-angle-brackets-html-encoded" %}

Ce laboratoire contient une vulnérabilité XSS réfléchi dans la fonctionnalité de recherche du blog : le contenu fourni par l’utilisateur est injecté dans la valeur d’un attribut `value` d’un `<input>`, et les chevrons `<` et `>` sont encodés en HTML (`&lt;`, `&gt;`). L’objectif est d’injecter un nouvel attribut qui déclenche `alert()`.

<figure><img src="../../.gitbook/assets/{71527070-CD57-4432-8AD8-7E00987CB4F4}.png" alt=""><figcaption></figcaption></figure>

#### Observations

* Le texte saisi apparaît dans l’attribut `value` de l’input.
* Tenter d’insérer `">test` est neutralisé par l’encodage des chevrons, donc on ne peut pas ouvrir une nouvelle balise de cette façon.

```
">test
```

<figure><img src="../../.gitbook/assets/{82974CE5-7E55-4164-8A8F-751731A6044B}.png" alt=""><figcaption></figcaption></figure>

En revanche, puisque la valeur est entourée par des guillemets, il est possible de fermer la valeur `value` et d’ajouter un nouvel attribut sur le même élément `<input>` en injectant une séquence contenant une guillemet de fermeture.

```javascript
hola" test="hello
```

<figure><img src="../../.gitbook/assets/{850D47D6-C680-4C82-BD99-5AD8970B57D3}.png" alt=""><figcaption></figcaption></figure>

1. Fermer la valeur `value` avec une double-quote injectée.
2. Ajouter un nouvel attribut d’événement (par ex. `onmouseover`) contenant l’appel à `alert()`.

```javascript
test" onmouseover="alert(0)
```

<figure><img src="../../.gitbook/assets/{0E533FFC-4354-4775-8107-4E803A6783B4}.png" alt=""><figcaption></figcaption></figure>

* Le payload ferme l’attribut `value` et ajoute `onmouseover="alert(0)"` à l’élément `<input>`.

<figure><img src="../../.gitbook/assets/{192F39F4-2CA5-4E94-A757-93B77022B775}.png" alt=""><figcaption></figcaption></figure>
