---
icon: folder-tree
---

# Force brute (.zip)

### Zip2john

**Décompression du fichier `.zip` - Bruteforce du mot de passe**\
Le fichier `.zip` est protégé par un mot de passe.

<figure><img src="../../.gitbook/assets/image (1148).png" alt="" width="563"><figcaption></figcaption></figure>

**Extraction du hash avec `zip2john`** :

Nous allons donc utiliser zip2john pour extraire le hash

```bash
zip2john 16162020_backup.zip > hash
```

<figure><img src="../../.gitbook/assets/image (1149).png" alt=""><figcaption></figcaption></figure>

**Cracking du mot de passe avec `john`** :

<pre class="language-bash"><code class="lang-bash"><strong>john -w:/usr/share/SecLists/Passwords/Leaked-Databases/rockyou.txt hash
</strong></code></pre>

**Résultat** : Mot de passe trouvé - `admin@it`.

<figure><img src="../../.gitbook/assets/image (1150).png" alt=""><figcaption></figcaption></figure>

### **fcrackzip**

#### **Crack du fichier ZIP avec fcrackzip**

Utilisation de fcrackzip pour tenter de trouver le mot de passe du fichier ZIP.

```bash
fcrackzip -v -u -D -p /usr/share/wordlists/rockyou.txt winrm_backup.zip
```

<figure><img src="../../.gitbook/assets/image (1625).png" alt=""><figcaption></figcaption></figure>
