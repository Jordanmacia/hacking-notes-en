---
description: >-
  Password attack notes for hash cracking, archive cracking, SSH key recovery,
  Hydra brute force, Hashcat wordlist workflows, KeePass, GPG, PFX, sucrack, and
  credential validation.
icon: key
tags:
  - password-attacks
  - brute-force
  - hashcat
  - hydra
  - hash-cracking
  - ssh-bruteforce
  - zip-cracking
  - pfx-cracking
  - keepass
  - gpg
  - wordlists
  - cewl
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
    visible: false
  actions:
    visible: true
---

# Password Attacks

Password attack notes for authorized labs and assessments: hash identification,
offline cracking, archive recovery, SSH key passphrases, Hydra workflows,
wordlist generation, and credential validation.

## Attack Techniques

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-hashtag" style="color:$primary;">:hashtag:</i></h3></td><td><h4>Hashed Password Cracking</h4></td><td>Identify hash formats, prepare cracking material, and run controlled password recovery workflows.</td><td><a href="brute-force-hashed-password.md">brute-force-hashed-password.md</a></td></tr><tr><td><h3><i class="fa-file-zipper" style="color:$primary;">:file-zipper:</i></h3></td><td><h4>ZIP Archive Cracking</h4></td><td>Recover ZIP archive passwords using extracted hashes and wordlist-based cracking workflows.</td><td><a href="brute-force-.zip.md">brute-force-.zip.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>SSH Key Passphrase Cracking</h4></td><td>Extract and crack SSH private key passphrases for authorized access validation.</td><td><a href="brute-force-ssh-key.md">brute-force-ssh-key.md</a></td></tr><tr><td><h3><i class="fa-list" style="color:$primary;">:list:</i></h3></td><td><h4>CeWL Website Wordlists</h4></td><td>Generate target-aware wordlists from website content for password testing and lab attacks.</td><td><a href="brute-force-web-site-content-cewl.md">brute-force-web-site-content-cewl.md</a></td></tr><tr><td><h3><i class="fa-server" style="color:$primary;">:server:</i></h3></td><td><h4>FTP Brute Force with Hydra</h4></td><td>Validate FTP credentials with Hydra using scoped username and password lists.</td><td><a href="brute-force-ftp-hydra.md">brute-force-ftp-hydra.md</a></td></tr><tr><td><h3><i class="fa-fingerprint" style="color:$primary;">:fingerprint:</i></h3></td><td><h4>Hash Type Identification with hashid</h4></td><td>Identify unknown hash formats before choosing a cracking mode or tool.</td><td><a href="hash-type-hashid.md">hash-type-hashid.md</a></td></tr><tr><td><h3><i class="fa-sliders" style="color:$primary;">:sliders:</i></h3></td><td><h4>Password Variants with Hashcat</h4></td><td>Create password mutations and rule-based candidates for more realistic cracking attempts.</td><td><a href="password-variants-hashcat.md">password-variants-hashcat.md</a></td></tr><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>SSH Brute Force with Hydra</h4></td><td>Run scoped SSH brute-force checks with Hydra against authorized targets.</td><td><a href="brute-force-ssh-hydra.md">brute-force-ssh-hydra.md</a></td></tr><tr><td><h3><i class="fa-database" style="color:$primary;">:database:</i></h3></td><td><h4>KeePass KDBX Cracking</h4></td><td>Extract KeePass database hashes and attempt password recovery with cracking tools.</td><td><a href="brute-force-keepass-.kdbx.md">brute-force-keepass-.kdbx.md</a></td></tr><tr><td><h3><i class="fa-shield-halved" style="color:$primary;">:shield-halved:</i></h3></td><td><h4>Salted Hash Cracking</h4></td><td>Prepare and crack salted hashes with the right hash format and cracking mode.</td><td><a href="bruteforce-salted-hashes.md">bruteforce-salted-hashes.md</a></td></tr><tr><td><h3><i class="fa-envelope" style="color:$primary;">:envelope:</i></h3></td><td><h4>GPG Message Passphrase Cracking</h4></td><td>Recover GPG message passphrases in lab scenarios using extracted cracking material.</td><td><a href="brute-force-message-gpg.md">brute-force-message-gpg.md</a></td></tr><tr><td><h3><i class="fa-user-lock" style="color:$primary;">:user-lock:</i></h3></td><td><h4>sucrack Local su Brute Force</h4></td><td>Test local su authentication attempts with sucrack in controlled Linux environments.</td><td><a href="brute-force-sucrack-su.md">brute-force-sucrack-su.md</a></td></tr><tr><td><h3><i class="fa-certificate" style="color:$primary;">:certificate:</i></h3></td><td><h4>PFX Certificate Cracking</h4></td><td>Extract and crack PFX certificate passphrases for authorized credential recovery.</td><td><a href="brute-force-.pfx.md">brute-force-.pfx.md</a></td></tr><tr><td><h3><i class="fa-lock" style="color:$primary;">:lock:</i></h3></td><td><h4>Encrypted OpenSSH Key Cracking</h4></td><td>Recover passphrases from encrypted OpenSSH private keys in lab and audit workflows.</td><td><a href="brute-force-openssh-.enc.md">brute-force-openssh-.enc.md</a></td></tr></tbody></table>

## Workflow

1. Identify the credential material: hash, archive, private key, database, certificate, or service login.
2. Confirm scope and avoid account lockouts before attempting online validation with tools such as Hydra.
3. Convert offline material into the right cracking format and identify the correct mode.
4. Build targeted wordlists and mutations with CeWL, Hashcat rules, and known password patterns.
5. Record commands, wordlists, cracking modes, recovered credentials, and validation evidence.

## Navigation Guide

* Use [Hash Type Identification with hashid](hash-type-hashid.md) before choosing a cracking mode.
* Use [Password Variants with Hashcat](password-variants-hashcat.md) and [CeWL Website Wordlists](brute-force-web-site-content-cewl.md) for better candidate generation.
* Use the archive, KeePass, GPG, PFX, SSH key, and OpenSSH pages for offline cracking workflows.
* Use the Hydra pages for scoped online credential validation against FTP or SSH.
