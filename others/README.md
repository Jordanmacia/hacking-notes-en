---
description: >-
  Ressources transverses, techniques pratiques, pivotement, brute force,
  transfert de fichiers et rapports.
icon: bookmark
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Ressources

### Techniques pratiques

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>Reverse Shell Generator</h4></td><td>Payloads, écouteurs et méthodes pour obtenir un shell distant.</td><td><a href="https://www.revshells.com/">https://www.revshells.com/</a></td></tr><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>Redirection de ports</h4></td><td>Port forwarding, tunnels et accès à des services internes.</td><td><a href="port-forwarding-techniques.md">port-forwarding-techniques.md</a></td></tr><tr><td><h3><i class="fa-file-arrow-up" style="color:$primary;">:file-arrow-up:</i></h3></td><td><h4>Transfert de fichiers</h4></td><td>Méthodes de transfert entre Linux, Windows et environnements restreints.</td><td><a href="file-transfer.md">file-transfer.md</a></td></tr><tr><td><h3><i class="fa-network-wired" style="color:$primary;">:network-wired:</i></h3></td><td><h4>Scan réseau manuel</h4></td><td>Vérifications réseau sans dépendre uniquement des scanners automatisés.</td><td><a href="network-manual-scan.md">network-manual-scan.md</a></td></tr><tr><td><h3><i class="fa-linux" style="color:$primary;">:linux:</i></h3></td><td><h4>Shell Linux interactif</h4></td><td>Amélioration de shells non interactifs et stabilisation de sessions.</td><td><a href="linux-upgrading-non-interactive-shells.md">linux-upgrading-non-interactive-shells.md</a></td></tr></tbody></table>

### Identifiants et post-exploitation

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Attaques par force brute</h4></td><td>Hydra, Hashcat, formats de hachage et attaques sur archives ou clés.</td><td><a href="brute-force-attacks/">brute-force-attacks</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>Dump mémoire KeePass</h4></td><td>Extraction d'informations depuis un dump mémoire KeePass.</td><td><a href="keepass-memory-dump-.mdp.md">keepass-memory-dump-.mdp.md</a></td></tr><tr><td><h3><i class="fa-firefox" style="color:$primary;">:firefox:</i></h3></td><td><h4>Profil Firefox</h4></td><td>Extraction d'identifiants et d'artefacts depuis un profil Firefox.</td><td><a href="extracting-credentials-from-firefox-profile.md">extracting-credentials-from-firefox-profile.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>Démarrer Linux sans mot de passe</h4></td><td>Récupération d'accès local via le démarrage et les options système.</td><td><a href="boot-linux-without-password.md">boot-linux-without-password.md</a></td></tr></tbody></table>

### Pivotement, évasion et rapports

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-route" style="color:$primary;">:route:</i></h3></td><td><h4>Pivotement</h4></td><td>Techniques de pivot réseau, proxy et redirections de ports.</td><td><a href="pivoting/">pivoting</a></td></tr><tr><td><h3><i class="fa-door-open" style="color:$primary;">:door-open:</i></h3></td><td><h4>Sortir de RBash</h4></td><td>Contournement de shells restreints et retour vers Bash.</td><td><a href="escaping-rbash-to-normal-bash-linux.md">escaping-rbash-to-normal-bash-linux.md</a></td></tr><tr><td><h3><i class="fa-python" style="color:$primary;">:python:</i></h3></td><td><h4>Sortir de Python</h4></td><td>Évasion depuis un contexte Python vers un shell système.</td><td><a href="escaping-python-to-normal-bash-linux.md">escaping-python-to-normal-bash-linux.md</a></td></tr><tr><td><h3><i class="fa-file-lines" style="color:$primary;">:file-lines:</i></h3></td><td><h4>Rapports professionnels</h4></td><td>Modèles et exemples de rapports LaTeX pour comptes rendus.</td><td><a href="professional-reports-latex/">professional-reports-latex</a></td></tr><tr><td><h3><i class="fa-book" style="color:$primary;">:book:</i></h3></td><td><h4>Guide eJPT</h4></td><td>Notes de préparation et ressources pour la certification eJPT.</td><td><a href="ejpt-certification-guide-pratique/">ejpt-certification-guide-pratique</a></td></tr><tr><td><h3><i class="fa-microchip" style="color:$primary;">:microchip:</i></h3></td><td><h4>Dépassement de tampon</h4></td><td>Exercices et méthodologie buffer overflow Linux et Windows.</td><td><a href="buffer-overflow/">buffer-overflow</a></td></tr></tbody></table>

### Notes complémentaires

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-image" style="color:$primary;">:image:</i></h3></td><td><h4>Stéganographie</h4></td><td>Extraction et dissimulation de données avec Steghide.</td><td><a href="steganography-steghide.md">steganography-steghide.md</a></td></tr><tr><td><h3><i class="fa-clock-rotate-left" style="color:$primary;">:clock-rotate-left:</i></h3></td><td><h4>Historique PowerShell</h4></td><td>Consultation des commandes PowerShell enregistrées.</td><td><a href="view-history-on-powershell.md">view-history-on-powershell.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$primary;">:folder-tree:</i></h3></td><td><h4>Flux de données alternatifs</h4></td><td>Abus et détection des Alternate Data Streams sous Windows.</td><td><a href="alternate-data-streams-ads.md">alternate-data-streams-ads.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Clé PuTTY vers OpenSSH</h4></td><td>Conversion de clés PuTTY pour une utilisation avec OpenSSH.</td><td><a href="convert-putty-key-to-openssh.md">convert-putty-key-to-openssh.md</a></td></tr><tr><td><h3><i class="fa-wand-magic-sparkles" style="color:$primary;">:wand-magic-sparkles:</i></h3></td><td><h4>Depix</h4></td><td>Récupération d'informations depuis des images pixelisées.</td><td><a href="depix-images.md">depix-images.md</a></td></tr></tbody></table>
