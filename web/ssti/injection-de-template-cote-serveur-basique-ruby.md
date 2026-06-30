---
icon: brackets-curly
---

# Injection de template côté serveur basique (Ruby)

### Basic server-side template injection

{% embed url="https://portswigger.net/web-security/server-side-template-injection/exploiting/lab-server-side-template-injection-basic" %}

L’application utilise des templates ERB de manière non sécurisée, ce qui la rend vulnérable à une **Server-Side Template Injection (SSTI)**.\
L’objectif est d’exécuter du code arbitraire pour **supprimer le fichier** `morale.txt` situé dans le home de Carlos :\
`/home/carlos/morale.txt`.

{% embed url="https://github.com/swisskyrepo/PayloadsAllTheThings/blob/master/Server%20Side%20Template%20Injection/Ruby.md" %}

#### 1. Identification du paramètre vulnérable

On repère un paramètre `message` dans l’application qui **reflète directement notre saisie** dans la page.\
C’est ce champ qui sera utilisé pour injecter du code ERB.

<figure><img src="../../.gitbook/assets/image (282).png" alt=""><figcaption></figcaption></figure>

#### 2. Vérifier l’exécution de code (test avec 7\*7)

On injecte une expression Ruby simple pour confirmer la SSTI :

```ruby
<%= 7*7 %>
```

Si la vulnérabilité est présente, la sortie affichera :

<figure><img src="../../.gitbook/assets/image (283).png" alt="" width="563"><figcaption></figcaption></figure>

Cela prouve que l’expression Ruby est évaluée dans le template côté serveur.

#### 3. Lire un fichier sensible : `/etc/passwd`

Une fois l’exécution confirmée, on tente de lire un fichier système pour valider l’accès au système de fichiers :

```ruby
<%= File.open('/etc/passwd').read %>
```

<figure><img src="../../.gitbook/assets/image (284).png" alt=""><figcaption></figcaption></figure>

Le contenu de `/etc/passwd` est alors renvoyé dans la réponse, confirmant qu’on peut lire des fichiers sur le serveur.

#### 4. Suppression du fichier `morale.txt` de Carlos

Pour finaliser le labo, on exécute une commande système afin de supprimer le fichier demandé :

```ruby
<%= system('rm /home/carlos/morale.txt') %>
```

Cette injection lance la commande `rm` côté serveur et supprime le fichier `morale.txt` dans le répertoire `/home/carlos/`.
