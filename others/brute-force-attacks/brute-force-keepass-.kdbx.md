---
icon: key
---

# Force brute - KeePass (.kdbx)

## **Crackage du fichier Keepass**

Dans le répertoire **Documents** de l'utilisateur **Kosure**, nous trouvons un fichier avec l'extension **.kdbx** (fichier Keepass).

<figure><img src="../../.gitbook/assets/{B4F89894-B8DC-43D7-8F49-C5C0AD0387CD}.png" alt=""><figcaption></figcaption></figure>

### **Extraction du hash du fichier KDBX**

Pour extraire le hash du fichier **KDBX**, nous utilisons l'outil **keepass2john**, qui fait partie de **John the Ripper** :

```bash
keepass2john CEH.kdbx
```

<figure><img src="../../.gitbook/assets/image (896).png" alt=""><figcaption></figcaption></figure>

### **Crackage du hash**

Nous utilisons **John the Ripper** pour effectuer une attaque par force brute sur le hash extrait, avec la liste de mots de passe **rockyou.txt** :

```bash
john --wordlist=/usr/share/wordlists/rockyou.txt hash
```

Le mot de passe découvert est :

* `moonshine1`

<figure><img src="../../.gitbook/assets/{73E24078-BE61-4C21-B2AF-291236ECEF55}.png" alt=""><figcaption></figcaption></figure>

### **Visualisation du contenu du fichier Keepass**

Nous utilisons **KeepassXC** pour ouvrir et visualiser le contenu du fichier **Keepass**

<figure><img src="../../.gitbook/assets/{56F3C508-D64D-447F-931A-D205498BA437}.png" alt=""><figcaption></figcaption></figure>
