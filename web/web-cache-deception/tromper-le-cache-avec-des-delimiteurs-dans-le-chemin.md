---
icon: shield-halved
---

# Tromper le cache avec des délimiteurs dans le chemin

### Exploiting path delimiters for web cache deception

{% embed url="https://portswigger.net/web-security/web-cache-deception/lab-wcd-exploiting-path-delimiters" %}

#### Contexte

**Lab :** _Exploiting path delimiters for web cache deception_\
**Objectif :** récupérer la **clé API** de l’utilisateur **carlos**.\
**Accès fourni :** connexion possible avec `wiener:peter`.\
**Aide :** une liste de caractères délimiteurs possibles est fournie par le lab.

{% embed url="https://portswigger.net/web-security/web-cache-deception/wcd-lab-delimiter-list" %}

<figure><img src="../../.gitbook/assets/{1E6EFECE-A0F3-4DF6-9D0E-1A6EBE6482B1}.png" alt=""><figcaption></figcaption></figure>

#### Observation initiale

* Sur la page **My account**, on voit un panneau qui affiche clairement **notre propre clé API**.
* En arrière-plan, l’accès normal déclenche une requête :

```bash
GET /my-account HTTP/2
```

Dans ce cas, **la réponse n’est pas servie depuis le cache** (pas de comportement de cache visible/interprété).

<figure><img src="../../.gitbook/assets/{E95ADD51-26B1-4D3C-A48F-3A6C758D04ED}.png" alt=""><figcaption></figcaption></figure>

#### Test des délimiteurs

* En ajoutant un **point-virgule** `;` dans le chemin, l’application **interprète quand même la route** vers `my-account`, mais cette fois **avec un comportement de cache**.

En utilisant **Intruder**, on vérifie plusieurs délimiteurs, et on constate que **le point-virgule fonctionne**.

<figure><img src="../../.gitbook/assets/{8DFE85D2-8813-472D-AD26-0AB0AF4E77B9}.png" alt=""><figcaption></figcaption></figure>

Exemple de chemin valide :

* `/my-account;test.js`

<figure><img src="../../.gitbook/assets/image (80).png" alt=""><figcaption></figcaption></figure>

#### Exploitation

But : faire en sorte que la victime visite une URL “piégée” pour que la réponse de **/my-account** soit **mise en cache**, puis la relire avec une autre variante afin d’obtenir les données de **carlos**.

Depuis l’**Exploit Server**, on redirige la victime vers :

```javascript
<script>
    document.location="https://0a5e005c048218fb80a3f0ec00c2000d.web-security-academy.net/my-account/my-account;test.js";
</script>
```

<figure><img src="../../.gitbook/assets/{F05779E6-A4C1-45E9-BE49-3D311E98BCA0}.png" alt=""><figcaption></figcaption></figure>

#### Récupération de la clé API

* Ensuite, on modifie l’URL et on accède à :
  * `/my-account;jordan.js`

Cette réponse contient alors **la clé API de carlos**.

<figure><img src="../../.gitbook/assets/{44422477-9CA3-462E-8C7E-951F71853DB6}.png" alt=""><figcaption></figcaption></figure>
