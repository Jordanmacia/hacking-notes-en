---
icon: magnifying-glass
---

# Searchsploit

{% hint style="info" %}
**Searchsploit** est un outil qui permet de rechercher rapidement des exploits connus et des fichiers liés à des vulnérabilités à partir de la base de données **Exploit-DB**. Il est utilisé en ligne de commande et fonctionne hors ligne, ce qui en fait un outil pratique pour les pentesters souhaitant identifier des exploits exploitables sur des systèmes vulnérables.
{% endhint %}

{% embed url="https://www.exploit-db.com/searchsploit" %}

#### **Basic Search**

Vous pouvez ajouter autant de termes de recherche que vous souhaitez. Dans l'image ci-dessous, nous recherchons des exploits contenant les termes « oracle » et « windows ».

```bash
searchsploit windows oracle 
```

<figure><img src="../.gitbook/assets/image (1036).png" alt=""><figcaption></figcaption></figure>

#### **Copying Exploit to Clipboard and Directory:**

Si vous souhaitez copier l'exploit dans le presse-papiers, utilisez « -p ». Par exemple : « searchsploit -p XYZ », où XYZ est l'ID de l'exploit. Si vous souhaitez copier l'exploit dans votre répertoire de travail actuel, utilisez « -m ». Par exemple : « searchsploit -m XYZ », où XYZ est l'ID de l'exploit

```
searchsploit -m 44553
```

<figure><img src="../.gitbook/assets/image (1037).png" alt=""><figcaption></figcaption></figure>

#### **Examine an Exploit**

Si vous souhaitez examiner ou étudier un exploit, utilisez « --examine ». Par exemple : « searchsploit XYZ --examine », où XYZ est l'ID de l'exploit.

```bash
searchsploit 44553 -examine
```

<figure><img src="../.gitbook/assets/image (1038).png" alt=""><figcaption></figcaption></figure>
