---
description: >-
  Password attack notes for hash cracking, archive cracking, SSH key recovery,
  Hydra brute force, Hashcat wordlist workflows, KeePass, GPG, PFX, sucrack, and
  credential validation.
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
    visible: false
  actions:
    visible: true
  anchors:
    visible: true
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
---

# Password Attacks

Password attack notes for authorized labs and assessments: hash identification, offline cracking, archive recovery, SSH key passphrases, Hydra workflows, wordlist generation, and credential validation.

## Attack Techniques

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Hashed Password Cracking</h4></td><td>Hashed password cracking notes for identifying hash formats, preparing wordlists and rules, running hashcat or John, and verifying recovered secrets.</td><td><a href="brute-force-hashed-password.md">brute-force-hashed-password.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$primary;">:folder-tree:</i></h3></td><td><h4>ZIP Archive Cracking</h4></td><td>ZIP archive brute force notes for identifying encrypted files, extracting crackable hashes, running John or hashcat, and validating recovered passwords.</td><td><a href="brute-force-.zip.md">brute-force-.zip.md</a></td></tr><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>SSH Key Passphrase Cracking</h4></td><td>SSH private key cracking notes for converting keys to hash formats, recovering passphrases with John, and validating access with recovered keys.</td><td><a href="brute-force-ssh-key.md">brute-force-ssh-key.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>CeWL Website Wordlists</h4></td><td>CeWL website wordlist notes for crawling target content, generating custom password candidates, and improving brute force attacks in pentests.</td><td><a href="brute-force-web-site-content-cewl.md">brute-force-web-site-content-cewl.md</a></td></tr><tr><td><h3><i class="fa-folder-open" style="color:$primary;">:folder-open:</i></h3></td><td><h4>FTP Brute Force with Hydra</h4></td><td>FTP brute force notes with Hydra for testing credentials, tuning wordlists, handling service responses, and validating authenticated FTP access.</td><td><a href="brute-force-ftp-hydra.md">brute-force-ftp-hydra.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Hash Type Identification with hashid</h4></td><td>hashid notes for identifying password hash types, comparing likely algorithms, and selecting the right cracking mode for John or hashcat.</td><td><a href="hash-type-hashid.md">hash-type-hashid.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Password Variants with Hashcat</h4></td><td>Hashcat password variant notes for masks, rules, mutations, and candidate generation to improve cracking coverage in authorized audits.</td><td><a href="password-variants-hashcat.md">password-variants-hashcat.md</a></td></tr><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>SSH Brute Force with Hydra</h4></td><td>SSH brute force notes with Hydra for username and password testing, rate-control considerations, service validation, and credential verification.</td><td><a href="brute-force-ssh-hydra.md">brute-force-ssh-hydra.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>KeePass KDBX Cracking</h4></td><td>KeePass KDBX brute force notes for extracting database hashes, cracking master passwords, and reviewing recovered vault entries during audits.</td><td><a href="brute-force-keepass-.kdbx.md">brute-force-keepass-.kdbx.md</a></td></tr><tr><td><h3><i class="fa-key" style="color:$primary;">:key:</i></h3></td><td><h4>Salted Hash Cracking</h4></td><td>Salted hash cracking notes for identifying salt formats, preparing hashcat or John inputs, choosing modes, and validating recovered passwords.</td><td><a href="bruteforce-salted-hashes.md">bruteforce-salted-hashes.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$primary;">:folder-tree:</i></h3></td><td><h4>GPG Message Passphrase Cracking</h4></td><td>GPG message brute force notes for handling encrypted files, testing passphrases, recovering plaintext, and documenting cryptographic attack steps.</td><td><a href="brute-force-message-gpg.md">brute-force-message-gpg.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$primary;">:folder-tree:</i></h3></td><td><h4>sucrack Local su Brute Force</h4></td><td>sucrack brute force notes for testing Linux su passwords locally, preparing user and wordlist inputs, and validating privilege escalation paths.</td><td><a href="brute-force-sucrack-su.md">brute-force-sucrack-su.md</a></td></tr><tr><td><h3><i class="fa-folder-tree" style="color:$primary;">:folder-tree:</i></h3></td><td><h4>PFX Certificate Cracking</h4></td><td>PFX certificate brute force notes for extracting hashes, cracking protected certificate bundles, and using recovered keys for authenticated access.</td><td><a href="brute-force-.pfx.md">brute-force-.pfx.md</a></td></tr><tr><td><h3><i class="fa-terminal" style="color:$primary;">:terminal:</i></h3></td><td><h4>Encrypted OpenSSH Key Cracking</h4></td><td>OpenSSH encrypted key brute force notes for extracting private key hashes, cracking passphrases, and validating SSH key authentication.</td><td><a href="brute-force-openssh-.enc.md">brute-force-openssh-.enc.md</a></td></tr></tbody></table>

### Workflow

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
