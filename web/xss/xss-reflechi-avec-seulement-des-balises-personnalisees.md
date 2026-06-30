---
icon: code
---

# XSS réfléchi avec seulement des balises personnalisées

### Reflected XSS into HTML context with all tags blocked except custom ones

{% embed url="https://portswigger.net/web-security/cross-site-scripting/contexts/lab-html-context-with-all-standard-tags-blocked" %}

Cette application bloque toutes les balises HTML « classiques » ; seules les balises personnalisées (custom elements) sont autorisées. L'objectif du lab : injecter une balise personnalisée qui exécute automatiquement `alert(document.cookie)` (ici on veut voler la cookie de session via l'alerte).

Observations et démarche (réformulées)

* Comme toutes les balises standards sont filtrées, la technique consiste à définir/insérer une balise personnalisée que le navigateur acceptera.
* Une balise personnalisée peut contenir des gestionnaires d'événements — mais certains événements ne se déclenchent que si l'élément peut recevoir le focus.
* Les éléments personnalisés ne sont focalisables par défaut ; il faut donc forcer la focalisation en ajoutant `tabindex=1` pour que l'événement lié s'exécute lorsqu'on interagit (par ex. en cliquant ou en tabulant).

<figure><img src="../../.gitbook/assets/{47A4F8DD-C576-40C6-95DC-61E37BF73CED}.png" alt=""><figcaption></figcaption></figure>

1. Balise simple — non focalisable (n'exécute pas l'alerte) :

```javascript
<jordan onfocus=alert(0)>HELLO
```

2. Même balise, rendue focalisable avec `tabindex` — le `onfocus` fonctionne :

```javascript
<jordan onfocus=alert(0) tabindex=1>HELLO
```

<figure><img src="../../.gitbook/assets/{CF497047-9854-4EB4-ABF3-0C2C4E2A8C28}.png" alt=""><figcaption></figcaption></figure>

Preuve de concept final (exfiltration via redirection)

* On construit une URL qui injecte la balise personnalisée avec un `onfocus` appelant `alert(document.cookie)` et on force le focus par `tabindex=1`.
* Exemple de payload à envoyer à la victime (injection URL-encodée dans le paramètre `search`) :

{% code overflow="wrap" %}
```javascript
<script>
location = 'https://0a07009c03dde34d825bba7b0028004d.web-security-academy.net/?search=%3Cjordan%20id=x%20onfocus=alert(document.cookie)%20tabindex=1%3E#x';
</script>
```
{% endcode %}
