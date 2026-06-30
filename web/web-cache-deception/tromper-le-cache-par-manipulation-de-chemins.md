---
icon: shield-halved
---

# Tromper le cache par manipulation de chemins

### Exploiting path mapping for web cache deception

{% embed url="https://portswigger.net/web-security/web-cache-deception/lab-wcd-exploiting-path-mapping" %}

#### Objectif du lab

Récupérer la **clé API** de l’utilisateur **carlos**.\
Identifiants fournis : **wiener:peter**.

#### Observations

* Dans **Mon compte** (my-account), la **clé API** apparaît **en clair** pour notre propre utilisateur.

<figure><img src="../../.gitbook/assets/{6D0C2C89-1F6B-48CA-B915-C9EDF0F5E9DE}.png" alt=""><figcaption></figcaption></figure>

* Au départ, rien n’indique directement (dans la réponse) qu’il y a de la **mise en cache**.

<figure><img src="../../.gitbook/assets/{A44A17EA-B46B-4E3B-89DF-96104A9B1F59}.png" alt=""><figcaption></figcaption></figure>

* En revanche, en ajoutant des segments à l’URL, l’application continue d’afficher la page **my-account**, ce qui suggère une logique de **mapping de routes** potentiellement compatible avec une mise en cache.

Exemples testés :

* `/my-account/TESTTTTTT` → l’application traite toujours ça comme **my-account**

<figure><img src="../../.gitbook/assets/{3B320FBE-E2BE-43DB-8AEC-6223464C1F8E}.png" alt=""><figcaption></figcaption></figure>

* `/my-account/TESTTT.js` → l’extension **.js** est acceptée et interprétée (utile pour tromper des règles de cache)

<figure><img src="../../.gitbook/assets/image (3133).png" alt=""><figcaption></figcaption></figure>

Depuis l’**Exploit Server**, forcer une victime à charger une URL de type “statique” pointant vers _my-account_ :

{% code overflow="wrap" %}
```javascript
<script>
    document.location="https://0afd005204a0683b803d1ce200320070.web-security-academy.net/my-account/jordan.js";
</script>
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{6ABD89DC-A971-48F3-8542-76823C922CFC}.png" alt=""><figcaption></figcaption></figure>

1. En visitant ensuite :
   * `/my-account/jordan.js`\
     on obtient une réponse qui affiche la **clé API de carlos**.

#### Résultat

La clé API de **carlos** est exposée via une URL “camouflée” (avec extension `.js`) qui permet de tirer parti du comportement de cache / de routage (`/my-account/<quelque_chose>.js`).

<figure><img src="../../.gitbook/assets/{A88CD920-5D43-48A2-834E-F59F2D901B5F}.png" alt=""><figcaption></figcaption></figure>
