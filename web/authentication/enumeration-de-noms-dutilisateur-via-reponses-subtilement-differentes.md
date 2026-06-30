---
icon: key
---

# Énumération de noms d’utilisateur via réponses subtilement différentes

### Username enumeration via subtly different respons

{% embed url="https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-subtly-different-responses" %}

Le site est légèrement vulnérable à l’énumération de noms d’utilisateur ainsi qu’au brute-force de mot de passe.\
Un compte utilise un nom d’utilisateur et un mot de passe présents dans les wordlists fournies.\
But : trouver un nom d’utilisateur valide, brute-forcer son mot de passe, puis accéder à la page **My account**.

#### Données fournies par le labo

* Wordlist de noms d’utilisateur (_Authentication lab usernames_).
* Wordlist de mots de passe (_Authentication lab passwords_).
* Formulaire de login standard.

{% embed url="https://portswigger.net/web-security/authentication/auth-lab-usernames" %}

{% embed url="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

#### Étape 1 – Énumération du nom d’utilisateur

1. Intercepter la requête du formulaire de connexion et l’envoyer dans **Intruder**.

<figure><img src="../../.gitbook/assets/{A9AEDE98-3182-4F84-8B46-6CDE553E6F73}.png" alt=""><figcaption></figcaption></figure>

* Lancer une attaque sur le paramètre **username** en utilisant la wordlist de noms d’utilisateur.
* Par défaut, le serveur renvoie le message :\
  `Invalid username or password`.

<figure><img src="../../.gitbook/assets/{67CBD3B5-A971-4FB9-BC5F-AE3223CE9A7A}.png" alt=""><figcaption></figcaption></figure>

* Dans les **settings** d’Intruder, définir une condition pour **ne pas faire match** cette réponse générique (afin de filtrer les réponses identiques).

<figure><img src="../../.gitbook/assets/{5511E563-9259-4565-8B7A-F2D5BB4378E2}.png" alt=""><figcaption></figcaption></figure>

* En observant les résultats, on repère une entrée dont la réponse diffère légèrement :\
  une réponse sans le point habituel dans le message, associée à l’utilisateur **alpha**.

<figure><img src="../../.gitbook/assets/{A935B1D0-1C22-4C85-9E6E-5086C6E04B2B}.png" alt=""><figcaption></figcaption></figure>

On en déduit que **alpha** est un nom d’utilisateur valide.

<figure><img src="../../.gitbook/assets/{3C49C1D2-8AA1-4E3F-A462-37A47F7A4F6E}.png" alt=""><figcaption></figcaption></figure>

#### Étape 2 – Brute-force du mot de passe

1. Garder la même requête de login, avec **alpha** fixé comme username.
2. Configurer Intruder pour lancer l’attaque sur le paramètre **password**, en utilisant la wordlist de mots de passe.
3. Lancer l’attaque et comparer les réponses du serveur.
4. Pour le mot de passe **123456**, la réponse est un **302** marqué comme _ok_ dans les notes, ce qui indique que la tentative de connexion a réussi.

<figure><img src="../../.gitbook/assets/{BA33590D-70A6-451D-8F07-77A448F154FA}.png" alt=""><figcaption></figcaption></figure>
