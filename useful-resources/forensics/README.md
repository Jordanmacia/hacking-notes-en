---
description: >-
  Forensics helper notes for steganography, Steghide, image recovery, and Depix
  workflows used in CTFs and offensive security labs.
icon: fingerprint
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
tags:
  - forensics
  - steganography
  - steghide
  - depix
  - image-recovery
---

# Forensics

Small forensic helper notes for media files, hidden data, and image recovery tasks that appear in CTFs, labs, and practical investigations.

## Forensics Resources

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-image" style="color:$primary;">:image:</i></h3></td><td><h4>Steganography - Steghide</h4></td><td>Steghide steganography notes for extracting hidden files from images or audio, testing passphrases, and validating embedded data during CTFs.</td><td><a href="steganography-steghide.md">steganography-steghide.md</a></td></tr><tr><td><h3><i class="fa-image" style="color:$primary;">:image:</i></h3></td><td><h4>Depix Images</h4></td><td>Depix image recovery notes for reversing pixelated text, preparing source images, running Depix, and validating recovered secrets during OSINT work.</td><td><a href="depix-images.md">depix-images.md</a></td></tr></tbody></table>

### Workflow

1. Identify whether the challenge involves hidden data, metadata, image artifacts, or visual redaction.
2. Try low-impact inspection first before destructive transformations.
3. Record exact commands, input files, output files, and recovered evidence.
