---
icon: terminal
---

# Force brute (clé SSH)

### **Décryptage de la Clé SSH :**

La clé SSH extraite est protégée par un mot de passe. Nous utilisons `ssh2john` pour convertir la clé au format utilisable par `john` et lançons une attaque par force brute :

<figure><img src="../../.gitbook/assets/{5368B79E-2E0F-45B7-8896-89E2EADC84F9}.png" alt="" width="371"><figcaption></figcaption></figure>

```bash
ssh2john id_rsa > id_rsa.hash
```

<figure><img src="../../.gitbook/assets/image (2419).png" alt=""><figcaption></figcaption></figure>

```bash
john -w:/usr/share/SecLists/Passwords/Leaked-Databases/rockyou.txt id_rsa.hash
```

<figure><img src="../../.gitbook/assets/image (2420).png" alt="" width="563"><figcaption></figcaption></figure>

Mot de passe trouvé : `hunter`.

```bash
ssh -i id_rsa david@10.10.10.165
```

<figure><img src="../../.gitbook/assets/image (2421).png" alt="" width="563"><figcaption></figcaption></figure>
