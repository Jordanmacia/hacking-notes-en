---
icon: face-woozy
---

# Poisoning avec cookie non indexé

### Web cache poisoning with an unkeyed cookie

{% embed url="https://portswigger.net/web-security/web-cache-poisoning/exploiting-design-flaws/lab-web-cache-poisoning-with-an-unkeyed-cookie" %}

Ce laboratoire est vulnérable au _web cache poisoning_ car les cookies ne sont pas inclus dans la clé de cache. Un utilisateur légitime visite régulièrement la page d’accueil.\
L’objectif est d’empoisonner le cache avec une réponse qui exécute `alert(1)` dans le navigateur de la victime.

#### Analyse de la réponse

* On intercepte la requête vers la racine (`/`).
* Dans la réponse HTML, on observe un script JavaScript contenant des données dynamiques :

```javascript
<script>
  data = {
    "host":"0ab5006d03269ea785b94a9e000100c5.web-security-academy.net",
    "path":"/",
    "frontend":"prod-cache-01"
  }
</script>
```

* Le champ `frontend` correspond à la valeur d’un cookie envoyé par le navigateur

#### Observation du cookie

* Dans la requête, un cookie nommé `fehost` est présent :

```bash
fehost=prod-cache-01
```

* Cette valeur est directement réutilisée dans la réponse sans être intégrée à la clé de cache.

<figure><img src="../../.gitbook/assets/{07D90C20-F8F7-4821-95C8-7142DBB12738}.png" alt=""><figcaption></figcaption></figure>

#### Manipulation du cookie

* En modifiant la valeur du cookie `fehost`, on constate que la réponse reflète immédiatement la nouvelle valeur :

```bash
fehost=test
```

* Cela confirme que le cookie est **non indexé dans le cache** et qu’il influence le contenu mis en cache.

<figure><img src="../../.gitbook/assets/{BEF704EB-BEDE-42C4-8612-2C71E2DE82A2}.png" alt=""><figcaption></figcaption></figure>

#### Injection de payload

* On injecte alors une valeur malveillante dans le cookie afin de casser le contexte JavaScript et d’exécuter du code arbitraire :

```javascript
test"-alert(1)-"efffe
```

<figure><img src="../../.gitbook/assets/{27D4A359-AE55-4B4A-A5F7-7DF4E04072BA}.png" alt=""><figcaption></figcaption></figure>

* Le payload s’échappe de la chaîne JavaScript et injecte un appel à `alert(1)`.

<figure><img src="../../.gitbook/assets/{FC59DDFE-FF56-4E6A-AD69-C21EFF02B573}.png" alt=""><figcaption></figcaption></figure>
