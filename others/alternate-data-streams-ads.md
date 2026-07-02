---
description: >-
  Windows Alternate Data Streams (ADS) notes for hiding data in NTFS files, discovering
  streams, extracting content, and validating forensic evidence during pentests.
icon: folder-tree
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

# Alternate Data Streams (ADS)

> Alternate Data Streams (ADS) is a feature of **NTFS** file systems on Windows that allows multiple data streams to be associated with a single file. These additional streams may contain hidden information that is not visible during traditional inspection of the file. We will exploit this functionality to discover the **root flag**.

Attackers and pentesters can use ADS to:

***Hide malicious files** (eg: an executable hidden in a text file).
***Avoid detection by antivirus** and certain security tools.
***Maintain persistence** on a compromised machine.

**Example with Notepad**:

```sh
notepad test.txt:secret.txt
```

Here, `secret.txt` is a hidden file attached to `test.txt`.

Hidden files are not visible with `dir`, but you can list them with:

```sh
dir /r
```

<figure><img src="../.gitbook/assets/image (2920).png" alt=""><figcaption></figcaption></figure>

**Another example: injection of an executable into an ADS**:

```bash
type payload.exe > windowslog.txt:winpeas.txt
```

This inserts `payload.exe` into the alternate stream `winpeas.txt` attached to `windowslog.txt`.

**Executing the hidden file**:

```sh
start windowslog.txt:winpeas.exe
```

This runs `winpeas.exe`, although it is hidden in an ADS.

**Creating a Symbolic Link for Hidden Execution**

A symbolic link can be used to trick a user into executing a hidden binary.

**Exemple** :

```sh
mklink wupadate.exe C:/Temp/windowslog.txt:winpeas.exe
```

This symbolic link `wupdate.exe` points to the hidden ADS file.

```bash
wupdate 
```

If a user types `wupdate`, the `winpeas.exe` program will run.

<figure><img src="../.gitbook/assets/image (2921).png" alt=""><figcaption></figcaption></figure>

### **Viewing ADS Content**

<figure><img src="../.gitbook/assets/image (2618).png" alt=""><figcaption></figcaption></figure>

#### **1. Checking Alternative Data Streams (ADS)**

Check whether the **hm.txt** file on the **Administrator** desktop contains alternate data streams. Use the following command:

```bash
dir /r C:/Users/Administrator/Desktop/hm.txt
```

This command lists all alternative data streams associated with the **hm.txt** file. If an alternative data stream is present, it will be displayed.

<figure><img src="../.gitbook/assets/image (2619).png" alt=""><figcaption></figcaption></figure>

#### **2. Viewing the contents of an alternate data stream**

If we find a flow of alternative resources associated with the file, our options are contained with the following command:

```powershell
more < C:/Users/Administrator/Desktop/hm.txt:root.txt
```

This allows us to read the contents of the **root.txt** stream and retrieve the **root flag:)**

<figure><img src="../.gitbook/assets/{9BEF4608-9E98-4CFF-9CDA-891D64DD7959}.png" alt=""><figcaption></figcaption></figure>
