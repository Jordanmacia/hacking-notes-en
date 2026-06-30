---
icon: key
---

# Énumération de nom d’utilisateur par verrouillage de compte

### Username enumeration via account lock

{% embed url="https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-account-lock" %}

L’application met en place un verrouillage de compte après plusieurs tentatives ratées, mais la logique est imparfaite. On peut s’en servir pour :

1. Découvrir un nom d’utilisateur valide.
2. Forcer brutalement son mot de passe.
3. Accéder à sa page de compte.

Les listes fournies sont :

{% embed url="https://portswigger.net/web-security/authentication/auth-lab-usernames" %}

{% embed url="https://portswigger.net/web-security/authentication/auth-lab-passwords" %}

* Le **verrouillage du compte** ne se produit **que si le nom d’utilisateur est valide**.
* Pour les utilisateurs inexistants, même après plusieurs tentatives, le comportement reste différent (pas de vrai lock, même message/réponse).
* On peut donc distinguer un utilisateur existant d’un utilisateur inexistant uniquement en observant les réponses.

<figure><img src="../../.gitbook/assets/{990C1E33-5174-47C2-A076-89DB667CAD9C}.png" alt=""><figcaption></figcaption></figure>

#### 1. Détection d’un nom d’utilisateur valide

1. Envoyer les requêtes de login en **mode Intruder** avec la technique **Cluster Bomb** :
   * Un ensemble de candidats pour le champ _username_.
   * Un ensemble de mots de passe pour provoquer plusieurs échecs.
2. Configurer une **règle de correspondance (regex)** pour filtrer les réponses qui contiennent le message :
   * `Invalid username or password.`

<figure><img src="../../.gitbook/assets/{51BE5C26-72E2-49CE-B656-0A5E055B0999}.png" alt=""><figcaption></figcaption></figure>

* Analyser les résultats :
  * Les comptes **invalides** gardent un comportement uniforme.
  * Pour un compte **valide**, après un certain nombre d’essais ratés, la réponse change (verrouillage).

<figure><img src="../../.gitbook/assets/{5623C231-62EC-451F-A3C0-D01CED6E3857}.png" alt=""><figcaption></figcaption></figure>

1. En observant les réponses, on remarque que le nom d’utilisateur **`akamai`** se distingue des autres et révèle ce comportement lié au verrouillage de compte.\
   → **`akamai` est identifié comme nom d’utilisateur valide.**

#### 2. Brute-force du mot de passe du compte valide

1. Une fois `akamai` identifié comme utilisateur valide, on relance Intruder en **mode Sniper** :
   * Le champ _username_ reste fixé à `akamai`.
   * On fait varier uniquement le **mot de passe** avec la wordlist fournie (_Authentication lab passwords_).

<figure><img src="../../.gitbook/assets/{61A289C6-CD3D-4AA5-9EDF-5811F764EF0E}.png" alt=""><figcaption></figcaption></figure>

1. On examine à nouveau les réponses, en surveillant notamment :
   * Le **code de statut HTTP**.
   * La taille du corps de la réponse.
   * L’absence ou la modification du message d’erreur.
2. Lors du test du mot de passe **`chelsea`**, la réponse est différente (par exemple, **code HTTP différent** par rapport aux autres tentatives).\
   → On en déduit que le couple **`akamai` / `chelsea`** est correct.

<figure><img src="../../.gitbook/assets/{49B33C8D-8AAB-4470-8A77-2C2A510ED0E5}.png" alt=""><figcaption></figcaption></figure>
