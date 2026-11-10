---
description: WPA/WPA2 precomputed key and rainbow table workflows.
icon: gauge-high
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
  - wifi
  - wpa
  - wpa2
  - rainbow-tables
  - precomputed-keys
---

# Precomputed Attacks

These pages cover precomputed key workflows and legacy acceleration tools for WPA/WPA2 passphrase auditing.

## Contents

| Topic                                                                                                                   | Scope                                                           |
| ----------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| [Computation Speed Techniques - Rainbow Tables](./#computation-speed-techniques-rainbow-tables)                         | Understand precomputed key databases and their tradeoffs.       |
| [Cracking with Pyrit](./#cracking-with-pyrit)                                                                           | Compare Pyrit and Hashcat performance for WPA/WPA2 recovery.    |
| [Cracking with Cowpatty](./#cracking-with-cowpatty)                                                                     | Check password candidates against captured WPA/WPA2 handshakes. |
| [Cracking with Airolib](./#cracking-with-airolib)                                                                       | Build Airolib databases and test captured handshakes.           |
| [Creating a Rainbow Table with GenPMK](./#creating-a-rainbow-table-with-genpmk)                                         | Generate precomputed WPA/WPA2 keys for known ESSIDs.            |
| [Cowpatty Cracking Against a Rainbow Table](./#cowpatty-cracking-against-a-rainbow-table)                               | Use Cowpatty with GenPMK databases and capture files.           |
| [Pyrit Cracking Against a Rainbow Table](./#pyrit-cracking-against-a-rainbow-table)                                     | Use Pyrit with precomputed keys to check WPA/WPA2 handshakes.   |
| [Pyrit Database Attack Cracking](./#pyrit-database-attack-cracking)                                                     | Precompute keys in Pyrit and attack a captured handshake.       |
| [Pyrit Installation, Compilation, and Handshake Validation](./#pyrit-installation-compilation-and-handshake-validation) | Build legacy Pyrit and validate WPA/WPA2 capture quality.       |

## Computation Speed Techniques - Rainbow Tables <a href="#computation-speed-techniques-rainbow-tables" id="computation-speed-techniques-rainbow-tables"></a>

Rainbow tables speed up password recovery with precomputed hash values.

They move work from the recovery phase to the preparation phase. The table stores chains of precomputed values.

### Standard approach <a href="#computation-speed-techniques-rainbow-tables-standard-approach" id="computation-speed-techniques-rainbow-tables-standard-approach"></a>

For each password candidate:

* Hash it.
* Compare it with the target hash.
* Check whether they match.

### Rainbow table approach <a href="#computation-speed-techniques-rainbow-tables-rainbow-table-approach" id="computation-speed-techniques-rainbow-tables-rainbow-table-approach"></a>

Use a dictionary of precomputed hash chains. This avoids recalculating every hash during the lookup.

The trade-off is storage space. Faster lookups require a larger precomputed table.

<figure><img src="../../../.gitbook/assets/image (455).png" alt=""><figcaption></figcaption></figure>

***

## Cracking with Pyrit <a href="#cracking-with-pyrit" id="cracking-with-pyrit"></a>

This test compares password recovery performance with Pyrit and Hashcat. Each tool uses the same capture and password list.

The target password is `92212345`.

### Extract the hash <a href="#cracking-with-pyrit-extract-the-hash" id="cracking-with-pyrit-extract-the-hash"></a>

{% code overflow="wrap" %}
```bash
wpapcap2john Capture-01.cap > Hash
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (6) (1).png" alt=""><figcaption></figcaption></figure>

View the extracted hashes:

{% code overflow="wrap" %}
```bash
cat Hash
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (1) (1) (1) (1) (1).png" alt=""><figcaption></figcaption></figure>

### Create the password list <a href="#cracking-with-pyrit-create-the-password-list" id="cracking-with-pyrit-create-the-password-list"></a>

Create a `passwords.txt` file with 100,000 candidates:

{% code overflow="wrap" %}
```bash
seq 92162345 92262345 > passwords.txt
```
{% endcode %}

### Test with John <a href="#cracking-with-pyrit-test-with-john" id="cracking-with-pyrit-test-with-john"></a>

Run the recovery:

{% code overflow="wrap" %}
```bash
john --format=wpapsk -w=passwords.txt Hash
```
{% endcode %}

This takes about 1 minute and 40 seconds.

<figure><img src="../../../.gitbook/assets/image (2) (1) (1) (1).png" alt=""><figcaption></figcaption></figure>

### Test with Pyrit <a href="#cracking-with-pyrit-test-with-pyrit" id="cracking-with-pyrit-test-with-pyrit"></a>

Next, identify the access point name. It is `Jordan`.

{% code overflow="wrap" %}
```bash
echo -n "$(cat hash.22000 | cut -d'*' -f6)" | xxd -r -p
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (3) (1) (1).png" alt=""><figcaption></figcaption></figure>

Pyrit uses `attack_passthrough` to calculate `PMK = PBKDF2(ESSID, password)` for every `passwords.txt` entry. It compares each result with the handshake.

{% code overflow="wrap" %}
```bash
pyrit -r Capture-01.cap -e Jordan -i passwords.txt attack_passthrough
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (5) (1) (1).png" alt=""><figcaption></figcaption></figure>

This takes 1 min 29 seconds.

### Compare with Hashcat <a href="#cracking-with-pyrit-compare-with-hashcat" id="cracking-with-pyrit-compare-with-hashcat"></a>

The equivalent Hashcat workflow begins by converting the capture:

```bash
hcxpcapngtool -o hash.22000 Capture-01.cap
```

Then run the recovery:

{% code overflow="wrap" %}
```bash
hashcat -m 22000 hash.22000 passwords.txt
```
{% endcode %}

This takes about 1 minute and 30 seconds.

<figure><img src="../../../.gitbook/assets/image (4) (1) (1).png" alt=""><figcaption></figcaption></figure>

***

## Cracking with Cowpatty <a href="#cracking-with-cowpatty" id="cracking-with-cowpatty"></a>

Cowpatty is installed by default in Parrot. It can test password lists against captured handshakes.

### Check the tool <a href="#cracking-with-cowpatty-check-the-tool" id="cracking-with-cowpatty-check-the-tool"></a>

{% code overflow="wrap" %}
```bash
cowpatty
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (6) (1) (1).png" alt=""><figcaption></figcaption></figure>

### Run the test <a href="#cracking-with-cowpatty-run-the-test" id="cracking-with-cowpatty-run-the-test"></a>

Provide the capture file, password list, and network name. The target password is `92212345`. The list contains 500,000 candidates.

{% code overflow="wrap" %}
```bash
cowpatty -r Capture-01.cap -f passwords.txt -s jordan
```
{% endcode %}

Cowpatty tests about 10,000 passwords per second in this run.

<figure><img src="../../../.gitbook/assets/image (7).png" alt=""><figcaption></figcaption></figure>

***

## Cracking with Airolib <a href="#cracking-with-airolib" id="cracking-with-airolib"></a>

Airolib-ng stores password candidates and network names in an SQLite database.

### Import password candidates <a href="#cracking-with-airolib-import-password-candidates" id="cracking-with-airolib-import-password-candidates"></a>

Import the `passwords.txt` file:

{% code overflow="wrap" %}
```bash
airolib-ng password-airolib --import passwd passwords.txt
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (8).png" alt=""><figcaption></figcaption></figure>

This creates an SQLite database.

<figure><img src="../../../.gitbook/assets/image (9).png" alt=""><figcaption></figcaption></figure>

### Import the network name <a href="#cracking-with-airolib-import-the-network-name" id="cracking-with-airolib-import-the-network-name"></a>

Create an ESSID file with the access point name:

{% code overflow="wrap" %}
```bash
echo "jordan" > essid.lst
```
{% endcode %}

Import the ESSID file:

{% code overflow="wrap" %}
```bash
airolib-ng password-airolib --import essid essid.lst
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (10).png" alt=""><figcaption></figcaption></figure>

Check the database status:

{% code overflow="wrap" %}
```bash
airolib-ng password-airolib --stats
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (11).png" alt=""><figcaption></figcaption></figure>

Clean the database before generating the values:

{% code overflow="wrap" %}
```bash
airolib-ng password-airolib --clean all
```
{% endcode %}

### Generate the database <a href="#cracking-with-airolib-generate-the-database" id="cracking-with-airolib-generate-the-database"></a>

Generate the precomputed values. This takes about 10 minutes.

{% code overflow="wrap" %}
```bash
airolib-ng password-airolib --batch
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (12).png" alt=""><figcaption></figcaption></figure>

### Test the capture <a href="#cracking-with-airolib-test-the-capture" id="cracking-with-airolib-test-the-capture"></a>

Use Aircrack-ng with the Airolib database:

{% code overflow="wrap" %}
```bash
aircrack-ng -r password-airolib Capture-01.cap
```
{% endcode %}

This takes less than 1.5 seconds.

<figure><img src="../../../.gitbook/assets/image (13).png" alt=""><figcaption></figcaption></figure>

***

## Creating a Rainbow Table with GenPMK <a href="#creating-a-rainbow-table-with-genpmk" id="creating-a-rainbow-table-with-genpmk"></a>

GenPMK creates a precomputed PMK database from a password list and network name.

Each password produces a key for one specific ESSID. Generating these values beforehand speeds up later lookups.

### Check the tool <a href="#creating-a-rainbow-table-with-genpmk-check-the-tool" id="creating-a-rainbow-table-with-genpmk-check-the-tool"></a>

{% code overflow="wrap" %}
```bash
genpmk
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (14).png" alt=""><figcaption></figcaption></figure>

### Generate the database <a href="#creating-a-rainbow-table-with-genpmk-generate-the-database" id="creating-a-rainbow-table-with-genpmk-generate-the-database"></a>

Use the password list and ESSID to create the `dic.genpmk` database:

{% code overflow="wrap" %}
```bash
genpmk -f passwords.txt -s jordan -d dic.genpmk
```
{% endcode %}

The parameters are:

* `-f passwords.txt` imports the password candidates.
* `-s jordan` sets the target network name.
* `-d dic.genpmk` defines the output database.

The generated database can be reused for the same ESSID. It avoids calculating the same keys again.

<figure><img src="../../../.gitbook/assets/image (15).png" alt=""><figcaption></figcaption></figure>

***

## Cowpatty Cracking Against a Rainbow Table <a href="#cowpatty-cracking-against-a-rainbow-table" id="cowpatty-cracking-against-a-rainbow-table"></a>

After creating a GenPMK database, Cowpatty can use it to check a captured handshake.

The database and capture must use the same network name. Here, the ESSID is `jordan`.

### Run the lookup <a href="#cowpatty-cracking-against-a-rainbow-table-run-the-lookup" id="cowpatty-cracking-against-a-rainbow-table-run-the-lookup"></a>

Use the precomputed `dic.genpmk` database with the capture:

{% code overflow="wrap" %}
```bash
cowpatty -d dic.genpmk -r Capture-01.cap -s jordan
```
{% endcode %}

The parameters are:

* `-d dic.genpmk` selects the GenPMK database.
* `-r Capture-01.cap` provides the captured handshake.
* `-s jordan` sets the target network name.

Cowpatty finds the password in less than 0.03 seconds. The lookup rate is 445,106 passwords per second.

Precomputed values make the lookup much faster. They avoid recalculating every candidate during this step.

<figure><img src="../../../.gitbook/assets/image (16).png" alt=""><figcaption></figcaption></figure>

***

## Pyrit Cracking Against a Rainbow Table <a href="#pyrit-cracking-against-a-rainbow-table" id="pyrit-cracking-against-a-rainbow-table"></a>

The `dic.genpmk` database can also be used with Pyrit.

Pyrit uses `attack_cowpatty` to check the precomputed values against the captured handshake. The ESSID must match the one used when creating the database.

<figure><img src="../../../.gitbook/assets/image (17).png" alt=""><figcaption></figcaption></figure>

### Run the lookup <a href="#pyrit-cracking-against-a-rainbow-table-run-the-lookup" id="pyrit-cracking-against-a-rainbow-table-run-the-lookup"></a>

Use the database, capture, and network name:

{% code overflow="wrap" %}
```bash
pyrit -e jordan -i dic.genpmk -r Capture-01.cap attack_cowpatty
```
{% endcode %}

The parameters are:

* `-e jordan` sets the target network name.
* `-i dic.genpmk` imports the precomputed database.
* `-r Capture-01.cap` provides the captured handshake.

Pyrit finds the password immediately. It checks about 2 million passwords per second.

The precomputed database avoids recalculating each candidate during the lookup.

<figure><img src="../../../.gitbook/assets/image (18).png" alt=""><figcaption></figcaption></figure>

***

## Pyrit Database Attack Cracking <a href="#pyrit-database-attack-cracking" id="pyrit-database-attack-cracking"></a>

Pyrit database attacks precompute keys before testing the capture. This makes the final lookup very fast.

The workflow imports password candidates, adds the target ESSID, and generates the required values.

<figure><img src="../../../.gitbook/assets/image (19).png" alt=""><figcaption></figcaption></figure>

### Import password candidates <a href="#pyrit-database-attack-cracking-import-password-candidates" id="pyrit-database-attack-cracking-import-password-candidates"></a>

Import the password list into the Pyrit database:

{% code overflow="wrap" %}
```bash
pyrit -i passwords.txt import_passwords
```
{% endcode %}

### Create the ESSID <a href="#pyrit-database-attack-cracking-create-the-essid" id="pyrit-database-attack-cracking-create-the-essid"></a>

Add the target network name:

<figure><img src="../../../.gitbook/assets/image (20).png" alt=""><figcaption></figcaption></figure>

{% code overflow="wrap" %}
```bash
pyrit -e jordan create_essid
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (21).png" alt=""><figcaption></figcaption></figure>

### Precompute the keys <a href="#pyrit-database-attack-cracking-precompute-the-keys" id="pyrit-database-attack-cracking-precompute-the-keys"></a>

Generate the database values for the imported passwords and ESSID:

{% code overflow="wrap" %}
```bash
pyrit batch
```
{% endcode %}

### Test the capture <a href="#pyrit-database-attack-cracking-test-the-capture" id="pyrit-database-attack-cracking-test-the-capture"></a>

Run the database attack against the captured handshake:

{% code overflow="wrap" %}
```bash
pyrit -r Capture-01.cap attack_db
```
{% endcode %}

This test takes 0.0001 seconds. Pyrit checks about 93 million passwords per second.

The precomputed database avoids calculating each password during the final lookup.

<figure><img src="../../../.gitbook/assets/image (23).png" alt=""><figcaption></figcaption></figure>

***

## Pyrit Installation, Compilation, and Handshake Validation <a href="#pyrit-installation-compilation-and-handshake-validation" id="pyrit-installation-compilation-and-handshake-validation"></a>

Pyrit can help validate WPA/WPA2 handshake captures and reduce false positives. Use it with approved captures and documented scope.

{% embed url="https://github.com/JPaulMora/Pyrit" %}

{% hint style="warning" %}
Pyrit is abandoned. It depends on Python 2.7 and OpenSSL 1.1.1, which are end-of-life. Do not install it on a production system.
{% endhint %}

### Build overview <a href="#pyrit-installation-compilation-and-handshake-validation-build-overview" id="pyrit-installation-compilation-and-handshake-validation-build-overview"></a>

This build needs a separate OpenSSL installation, Python 2.7, and compatibility patches. Use a disposable virtual machine or container.

1. Install the build dependencies.
2. Compile OpenSSL 1.1.1w and Python 2.7.18.
3. Patch and compile Pyrit.
4. Configure the runtime library path and verify the result.

### Prerequisites <a href="#pyrit-installation-compilation-and-handshake-validation-prerequisites" id="pyrit-installation-compilation-and-handshake-validation-prerequisites"></a>

Install these build dependencies:

`build-essential git libssl-dev libpcap-dev zlib1g-dev libbz2-dev libreadline-dev libsqlite3-dev libncurses5-dev libgdbm-dev libffi-dev libnss3-dev wget`

`python2-dev` is no longer available. Build Python 2.7.18 from source instead.

### Build the legacy dependencies <a href="#pyrit-installation-compilation-and-handshake-validation-build-the-legacy-dependencies" id="pyrit-installation-compilation-and-handshake-validation-build-the-legacy-dependencies"></a>

#### OpenSSL 1.1.1w <a href="#pyrit-installation-compilation-and-handshake-validation-openssl-111w" id="pyrit-installation-compilation-and-handshake-validation-openssl-111w"></a>

System OpenSSL 3.x is incompatible with this Python 2 workflow. Build OpenSSL 1.1.1w separately:

```bash
./config --prefix=/opt/openssl-1.1.1w --openssldir=/opt/openssl-1.1.1w shared zlib
make && sudo make install_sw
```

#### Python 2.7.18 <a href="#pyrit-installation-compilation-and-handshake-validation-python-2718" id="pyrit-installation-compilation-and-handshake-validation-python-2718"></a>

Build Python against the OpenSSL installation above:

```bash
CPPFLAGS="-I/opt/openssl-1.1.1w/include" LDFLAGS="-L/opt/openssl-1.1.1w/lib -Wl,-rpath=/opt/openssl-1.1.1w/lib" ./configure --enable-optimizations
make && sudo make altinstall
```

This installs `python2.7` without changing the system Python version.

### Prepare and compile Pyrit <a href="#pyrit-installation-compilation-and-handshake-validation-prepare-and-compile-pyrit" id="pyrit-installation-compilation-and-handshake-validation-prepare-and-compile-pyrit"></a>

#### Install pip2 <a href="#pyrit-installation-compilation-and-handshake-validation-install-pip2" id="pyrit-installation-compilation-and-handshake-validation-install-pip2"></a>

Run `get-pip.py` with `python2.7`.

#### Patch `setup.py` <a href="#pyrit-installation-compilation-and-handshake-validation-patch-setuppy" id="pyrit-installation-compilation-and-handshake-validation-patch-setuppy"></a>

Pyrit uses an old-style Python class. Replace `super().build_extension(ext)` with `build_ext.build_extension(self, ext)`.

Add `include_dirs` and `library_dirs` entries that point to the OpenSSL installation.

#### Compile with GCC 14 compatibility flags <a href="#pyrit-installation-compilation-and-handshake-validation-compile-with-gcc-14-compatibility-flags" id="pyrit-installation-compilation-and-handshake-validation-compile-with-gcc-14-compatibility-flags"></a>

The legacy C code triggers strict compiler errors on modern GCC versions:

```bash
CFLAGS="-Wno-error=implicit-int -Wno-error=implicit-function-declaration -Wno-error=int-conversion -Wno-error=incompatible-pointer-types" python2.7 setup.py build/install
```

#### Patch mixed Python syntax <a href="#pyrit-installation-compilation-and-handshake-validation-patch-mixed-python-syntax" id="pyrit-installation-compilation-and-handshake-validation-patch-mixed-python-syntax"></a>

Some files contain incompatible Python 3 syntax. Apply these compatibility changes:

* Replace f-strings with `%` formatting.
* Replace `print(..., file=sys.stderr)` with `print >> sys.stderr`.
* Remove `from e` from `raise` statements.
* Replace `import queue` with `import Queue as queue`.
* Replace `xmlrpc.client` and `xmlrpc.server` with `xmlrpclib` and `SimpleXMLRPCServer`.

### Configure the runtime library path <a href="#pyrit-installation-compilation-and-handshake-validation-configure-the-runtime-library-path" id="pyrit-installation-compilation-and-handshake-validation-configure-the-runtime-library-path"></a>

Set `LD_LIBRARY_PATH=/opt/openssl-1.1.1w/lib` in `.zshrc`. Pyrit then finds the required OpenSSL library at runtime.

### Verify the installation <a href="#pyrit-installation-compilation-and-handshake-validation-verify-the-installation" id="pyrit-installation-compilation-and-handshake-validation-verify-the-installation"></a>

Confirm that Pyrit detects the available processing cores. Then run its benchmark:

```bash
pyrit list_cores
pyrit benchmark
```

### Recommended alternatives <a href="#pyrit-installation-compilation-and-handshake-validation-recommended-alternatives" id="pyrit-installation-compilation-and-handshake-validation-recommended-alternatives"></a>

Prefer maintained tools for new assessments:

* `hashcat`
* `aircrack-ng`

They avoid the Python 2 and legacy OpenSSL dependency chain.

### Capture and validate handshakes <a href="#pyrit-installation-compilation-and-handshake-validation-capture-and-validate-handshakes" id="pyrit-installation-compilation-and-handshake-validation-capture-and-validate-handshakes"></a>

Use this workflow on a wireless network you own or are authorized to assess.

#### Capture target traffic <a href="#pyrit-installation-compilation-and-handshake-validation-capture-target-traffic" id="pyrit-installation-compilation-and-handshake-validation-capture-target-traffic"></a>

Capture traffic from the target network on its known channel:

{% code overflow="wrap" %}
```bash
airodump-ng --channel 1 -w CAPTURE --essid WIFI wlan0mon
```
{% endcode %}

#### Generate validation traffic <a href="#pyrit-installation-compilation-and-handshake-validation-generate-validation-traffic" id="pyrit-installation-compilation-and-handshake-validation-generate-validation-traffic"></a>

With explicit scope approval, send deauthentication frames to the specified client. This can prompt a reconnect and produce a new handshake:

{% code overflow="wrap" %}
```bash
aireplay-ng --deauth 0 -e WIFI -c FF:FF:FF:FF:FF:FF wlan0mon
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{3632C541-1951-464D-8587-E548F8772AC4}.png" alt=""><figcaption></figcaption></figure>

#### Validate captured handshakes <a href="#pyrit-installation-compilation-and-handshake-validation-validate-captured-handshakes" id="pyrit-installation-compilation-and-handshake-validation-validate-captured-handshakes"></a>

Analyze the capture with Pyrit. It reports handshakes available from the observed stations:

{% code overflow="wrap" %}
```bash
pyrit -r CAPTURE-01.cap analyze
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{D80376D6-C44D-4F8C-BCD0-9C8BF854C729}.png" alt=""><figcaption></figcaption></figure>
