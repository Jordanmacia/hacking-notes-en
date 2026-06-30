---
icon: face-woozy
---

# Empoisonnement du cache avec un en-tête non indexé

### Web cache poisoning with an unkeyed header

{% embed url="https://portswigger.net/web-security/web-cache-poisoning/exploiting-design-flaws/lab-web-cache-poisoning-with-an-unkeyed-header" %}

Cette application est vulnérable à un **empoisonnement du cache Web** car elle traite de manière dangereuse une entrée provenant d’un **en-tête non indexé** (unkeyed header).\
Un utilisateur légitime visite régulièrement la page d’accueil du site.

**Objectif :**\
Empoisonner le cache afin que la page d’accueil serve une réponse qui exécute `alert(document.cookie)` dans le navigateur de la victime.

<figure><img src="../../.gitbook/assets/{179229EB-5D9E-4D9E-9E35-A159EA43085D}.png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{94CD8715-1AD2-4EB7-AE7E-E0C9197F1B02}.png" alt=""><figcaption></figcaption></figure>

**Analyse du comportement du cache**

* En interceptant la requête vers la page principale, on observe dans la réponse un paramètre **`Age`**, indiquant que la ressource est mise en cache pendant **30 secondes**.

<figure><img src="../../.gitbook/assets/{5DAC2C14-2A32-4CFE-8F47-6E17F6E5FECD}.png" alt="" width="481"><figcaption></figcaption></figure>

* En ajoutant un paramètre arbitraire à l’URL, par exemple `?test=1`, on constate que :
  * La clé de cache est régénérée.
  * Le contenu mis en cache peut être modifié et servi aux autres utilisateurs pendant la durée du cache.

<figure><img src="../../.gitbook/assets/{DBC5E9F6-DCA1-4066-8943-C3B3ACBD6D6B}.png" alt=""><figcaption></figcaption></figure>

Si l’on parvient à empoisonner la réponse à la racine (`/`), tout visiteur verra ce contenu malveillant durant ces 30 secondes

**Recherche d’en-têtes exploitables**

* À l’aide de **Param Miner** dans Burp Suite :

<figure><img src="../../.gitbook/assets/{C15DCB8F-20F5-4081-B4B2-2C2F88B30A2D}.png" alt=""><figcaption></figcaption></figure>

* Depuis le **Repeater**, on utilise la fonction **Guess headers**.

<figure><img src="../../.gitbook/assets/{B56C9431-84E0-4335-978B-95908B200558}.png" alt="" width="563"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/{84E094DC-FDF5-4026-A9C8-1FB27790F06D}.png" alt="" width="563"><figcaption></figcaption></figure>

L’extension détecte un comportement d’empoisonnement du cache lié à l’en-tête **`X-Forwarded-Host`**.

<figure><img src="../../.gitbook/assets/image (245).png" alt=""><figcaption></figcaption></figure>

**Exploitation de l’en-tête non indexé**

* On ajoute l’en-tête suivant à la requête :

```http
X-Forwarded-Host: test.com
```

* La réponse inclut alors un chargement de ressource JavaScript depuis ce domaine.

<figure><img src="../../.gitbook/assets/{25847D5E-3B24-4BEF-8549-7390163BBDD4}.png" alt=""><figcaption></figcaption></figure>

* Lors du rechargement, l’application tente toujours de récupérer ce script, ce qui confirme que la réponse est bien mise en cache.

<figure><img src="../../.gitbook/assets/image (246).png" alt=""><figcaption></figcaption></figure>

**Redirection vers le serveur d’exploitation**

* On remplace la valeur de l’en-tête par le domaine du **serveur d’exploitation** :

```http
X-Forwarded-Host: exploit-0a1c0025035a473c807ce8e901e3001a.exploit-server.net
```

L’application cherche alors à charger la ressource suivante :

**Injection du payload malveillant**

* Sur le serveur d’exploitation, on crée le fichier :

```javascript
/resources/js/tracking.js
```

<figure><img src="../../.gitbook/assets/{34CE6099-2EAE-4767-A58C-6CAE0DCC8D77}.png" alt=""><figcaption></figcaption></figure>

Contenu du fichier :

```javascript
alert(document.cookie)
```

* Ce script est désormais inclus dans la réponse mise en cache.

<figure><img src="../../.gitbook/assets/{679B2E9B-86AD-486E-9DFD-E24382708011}.png" alt=""><figcaption></figcaption></figure>

**Résultat**

* Lorsqu’un utilisateur visite la page d’accueil pendant la durée de validité du cache :
  * Le navigateur charge le script empoisonné.
  * Une boîte de dialogue s’affiche avec `document.cookie`.

<figure><img src="../../.gitbook/assets/{6D7693AA-3695-46B7-B5D2-5FDD2B4B5DE7}.png" alt=""><figcaption></figcaption></figure>
