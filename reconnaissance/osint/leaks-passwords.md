---
description: >-
  OSINT notes for checking exposed credentials, data breaches, leaked passwords,
  password strength, and hash cracking resources.
icon: unlock-keyhole
---

# Leaks & Passwords

Credential leak analysis helps identify exposed emails, reused passwords, breached accounts, hashes, and password patterns that may affect the target organization.

## Secure passwords:

{% embed url="https://www.security.org/how-secure-is-my-password/" %}

> **This section allows you to evaluate the security of your passwords.** You can enter a password (securely, because it is not stored), and the tool provides an estimate of how long it would take an attacker to crack it with common techniques. It also offers tips for improving the strength of your passwords.

<figure><img src="../../.gitbook/assets/{588CFBB5-A586-4396-8F34-B087DDF7AE14}.png" alt=""><figcaption></figcaption></figure>

## Exposed email addresses:

{% embed url="https://haveibeenpwned.com/" %}

> This site checks to see if your email address or phone number has been involved in known data leaks. It can also check if specific passwords have been compromised in attacks. This is a reliable tool for determining whether you need to update your credentials.

<figure><img src="../../.gitbook/assets/{CA54C687-C544-4CA8-85DC-55A410083F23}.png" alt=""><figcaption></figcaption></figure>

## Exposed passwords:

### DeHashed

{% embed url="https://www.dehashed.com/" %}

> DeHashed allows you to search for information in leaked databases. It is an advanced tool for finding compromised credentials, IP addresses, and other data related to security breaches.

<figure><img src="../../.gitbook/assets/{0E6DF955-4898-4A4B-B77B-3E7146E710F5}.png" alt=""><figcaption></figcaption></figure>

### Phonebook

{% embed url="https://phonebook.cz/" %}

> This site acts as a directory to search for information associated with email addresses, phone numbers, and other public databases. It is useful for identifying personal information available online.

<figure><img src="../../.gitbook/assets/image (1086).png" alt=""><figcaption></figcaption></figure>

## Crack passwords:

### CrackStation

{% embed url="https://crackstation.net/" %}

> CrackStation is a free tool for decrypting hashed passwords using a large database of pre-computed hashes (rainbow tables). It supports popular hashing algorithms such as MD5, SHA-1 and SHA-256. It is a useful tool for testing password security during audits or ethics reviews.

<figure><img src="../../.gitbook/assets/image (1088).png" alt=""><figcaption></figcaption></figure>

### John the Ripper

> John the Ripper is an advanced password cracking tool that supports a wide variety of hashes and attack methods, including dictionary, brute force, and custom combination attacks. Highly customizable, it is ideal for penetration testing and security audits. Its flexibility allows it to be integrated with external dictionaries (like those of Weakpass) and adapted to different systems and scenarios.

<figure><img src="../../.gitbook/assets/image (1089).png" alt=""><figcaption></figcaption></figure>

## Large password dictionaries

{% embed url="https://weakpass.com/" %}

> **Weakpass** offers a collection of dictionaries designed for brute force attacks. These dictionaries include lists of common passwords, cultural patterns, and other frequently used combinations. Files are categorized by size and purpose, making them easy to use with tools like Hashcat or John the Ripper.

<figure><img src="../../.gitbook/assets/{1C9753F5-6629-4A38-BF74-EF9F0867D90F}.png" alt=""><figcaption></figcaption></figure>
