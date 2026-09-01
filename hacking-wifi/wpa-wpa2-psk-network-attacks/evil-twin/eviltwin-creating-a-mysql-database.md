---
description: Create the MySQL database used by the Evil Twin configuration.
icon: mask
---

# EvilTwin - Creating a MySQL Database

## Create the database

Create a MySQL database that matches the Evil Twin configuration.

Connect to MySQL:

{% code overflow="wrap" %}
```bash
mysql -u root
```
{% endcode %}

Create the `rogue_AP` database:

{% code overflow="wrap" %}
```bash
create database rogue_AP;
use rogue_AP;
```
{% endcode %}

Create the `wpa_keys` table with `password1` and `password2` columns:

{% code overflow="wrap" %}
```bash
create  table wpa_keys(password1 varchar(32), password2 varchar(32));
```
{% endcode %}

Finally, create `fakeap` and grant it privileges on this database:

{% code overflow="wrap" %}
```bash
create user fakeap@localhost identified by 'fakeap';

GRANT ALL PRIVILEGES ON rogue_AP.* TO 'fakeap'@'localhost';
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (478).png" alt=""><figcaption></figcaption></figure>
