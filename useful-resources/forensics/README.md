---
description: >-
  Forensics helper notes for steganography, Steghide, image recovery, and Depix
  workflows used in CTFs and offensive security labs.
icon: fingerprint
tags:
  - forensics
  - steganography
  - steghide
  - depix
  - image-recovery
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

# Forensics

Small forensic helper notes for media files, hidden data, and image recovery
tasks that appear in CTFs, labs, and practical investigations.

## Forensics Resources

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-image" style="color:$primary;">:image:</i></h3></td><td><h4>Steganography - Steghide</h4></td><td>Extract and hide data in media files using Steghide during CTF and forensic-style workflows.</td><td><a href="steganography-steghide.md">steganography-steghide.md</a></td></tr><tr><td><h3><i class="fa-wand-magic-sparkles" style="color:$primary;">:wand-magic-sparkles:</i></h3></td><td><h4>Depix Images</h4></td><td>Recover information from pixelated images and understand when Depix-style recovery is useful.</td><td><a href="depix-images.md">depix-images.md</a></td></tr></tbody></table>

## Workflow

1. Identify whether the challenge involves hidden data, metadata, image artifacts, or visual redaction.
2. Try low-impact inspection first before destructive transformations.
3. Record exact commands, input files, output files, and recovered evidence.

