---
icon: code
---

# XSS dans un template literal avec caractères Unicode échappés

### Reflected XSS into a template literal with angle brackets, single, double quotes, backslash and backticks Unicode-escaped

{% embed url="https://portswigger.net/web-security/cross-site-scripting/contexts/lab-javascript-template-literal-angle-brackets-single-double-quotes-backslash-backticks-escaped" %}

XSS réfléchi dans un template literal (backticks) où les chevrons `<` et `>` ainsi que les guillemets simples et doubles sont encodés, et la backtick est échappée en Unicode. L'objectif : provoquer l'exécution de `alert()` à l'intérieur du template string.

Le paramètre de recherche est reflété dans un template literal JavaScript. Il faut rompre la chaîne template pour exécuter `alert()` depuis la valeur reflétée.

<pre class="language-javascript"><code class="lang-javascript">var message = `2 search results for 'test'`;
<strong>document.getElementById('searchMessage').innerText = message;
</strong></code></pre>

<figure><img src="../../.gitbook/assets/image (416).png" alt=""><figcaption></figcaption></figure>

* Le caractère backtick (`` ` ``) délimite le template literal ; la page échappe la backtick fournie par l'utilisateur (ex : \`\`\` ou équivalent Unicode), empêchant une simple sortie.

<figure><img src="../../.gitbook/assets/image (417).png" alt=""><figcaption></figcaption></figure>

Exemple de différence d'interpolation en JS (illustration) :

```javascript
variable = "Testing"; 
console.log("La variable est: ${variable}") 
console.log(`La variable est: ${variable}`)
```

<figure><img src="../../.gitbook/assets/image (418).png" alt=""><figcaption></figcaption></figure>

La première ligne affiche littéralement `${variable}`, la deuxième interprète la variable grâce aux backticks.

* On tente d'insérer une expression d'interpolation qui exécute `alert()` :

```javascript
${alert(0)}
```

<figure><img src="../../.gitbook/assets/image (419).png" alt="" width="520"><figcaption></figcaption></figure>
