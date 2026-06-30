---
icon: key
---

# Dump mémoire KeePass (.mdp)

### **Keepass - analyse du dump mémoire**

{% embed url="https://github.com/matro7sh/keepass-dump-masterkey" %}

Nous exploitons le fichier `.dmp` avec un script Python :

```bash
python3 poc.py KeePassDumpFull.dmp
```

Cela révèle des caractères non lisibles. Une recherche en ligne nous mène à un mot de passe probable :

<figure><img src="../.gitbook/assets/image (724).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../.gitbook/assets/image (725).png" alt="" width="563"><figcaption></figcaption></figure>

**Résultat**: rødgrød med fløde

<figure><img src="../.gitbook/assets/image (726).png" alt="" width="563"><figcaption></figcaption></figure>
