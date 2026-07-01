---
description: >-
  Brute force attack notes for SSH, FTP, ZIP, PFX, KeePass KDBX, GPG messages,
  salted hashes, hash identification, CeWL wordlists, Hashcat, John the Ripper,
  Hydra, and sucrack.
icon: key
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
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

# Brute Force Attacks

<table data-view="cards" data-full-width="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Hashed Passwords</h4></td><td>Crack hashes with John the Ripper and validate recovered credentials.</td><td><a href="brute-force-hashed-password.md">brute-force-hashed-password.md</a></td></tr><tr><td><h3><i class="fa-file-zipper" style="color:$primary;">:file-zipper:</i></h3></td><td><h4>ZIP Archives</h4></td><td>Extract ZIP hashes and crack archive passwords with John or fcrackzip.</td><td><a href="brute-force-.zip.md">brute-force-.zip.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>SSH Keys</h4></td><td>Recover SSH private key passphrases with ssh2john and wordlists.</td><td><a href="brute-force-ssh-key.md">brute-force-ssh-key.md</a></td></tr><tr><td><h3><i class="fa-globe" style="color:$primary;">:globe:</i></h3></td><td><h4>CeWL Wordlists</h4></td><td>Generate target-specific wordlists from website content.</td><td><a href="brute-force-web-site-content-cewl.md">brute-force-web-site-content-cewl.md</a></td></tr><tr><td><h3><i class="fa-server" style="color:$primary;">:server:</i></h3></td><td><h4>FTP with Hydra</h4></td><td>Brute force FTP credentials with Hydra.</td><td><a href="brute-force-ftp-hydra.md">brute-force-ftp-hydra.md</a></td></tr><tr><td><h3><i class="fa-fingerprint" style="color:$primary;">:fingerprint:</i></h3></td><td><h4>Hash Identification</h4></td><td>Identify hash formats before selecting a cracking mode.</td><td><a href="hash-type-hashid.md">hash-type-hashid.md</a></td></tr><tr><td><h3><i class="fa-list" style="color:$primary;">:list:</i></h3></td><td><h4>Password Variants</h4></td><td>Create password mutations and rules for Hashcat workflows.</td><td><a href="password-variants-hashcat.md">password-variants-hashcat.md</a></td></tr><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>SSH with Hydra</h4></td><td>Brute force SSH logins with controlled threading and wordlists.</td><td><a href="brute-force-ssh-hydra.md">brute-force-ssh-hydra.md</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>KeePass KDBX</h4></td><td>Extract and crack KeePass database hashes.</td><td><a href="brute-force-keepass-.kdbx.md">brute-force-keepass-.kdbx.md</a></td></tr><tr><td><h3><i class="fa-fingerprint" style="color:$primary;">:fingerprint:</i></h3></td><td><h4>Salted Hashes</h4></td><td>Handle salted hash formats and custom cracking scripts.</td><td><a href="bruteforce-salted-hashes.md">bruteforce-salted-hashes.md</a></td></tr><tr><td><h3><i class="fa-envelope" style="color:$primary;">:envelope:</i></h3></td><td><h4>GPG Messages</h4></td><td>Import keys, extract hashes, and crack GPG passphrases.</td><td><a href="brute-force-message-gpg.md">brute-force-message-gpg.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>sucrack</h4></td><td>Brute force local `su` authentication with sucrack.</td><td><a href="brute-force-sucrack-su.md">brute-force-sucrack-su.md</a></td></tr><tr><td><h3><i class="fa-certificate" style="color:$primary;">:certificate:</i></h3></td><td><h4>PFX Certificates</h4></td><td>Crack PFX passwords and extract private keys or certificates.</td><td><a href="brute-force-.pfx.md">brute-force-.pfx.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>OpenSSH ENC Keys</h4></td><td>Crack encrypted OpenSSH key material.</td><td><a href="brute-force-openssh-.enc.md">brute-force-openssh-.enc.md</a></td></tr></tbody></table>
