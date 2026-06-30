---
icon: circle-nodes
---

# SNMP - Divulgation d'information (tâche cron)

## Port 161 - SNMP

{% embed url="https://book.hacktricks.xyz/network-services-pentesting/pentesting-snmp" %}

**Énumération SNMP**

Pour examiner les services SNMP exposés, nous avons utilisé la commande suivante

```bash
snmpbulkwalk -c public -v2c 10.10.11.136 > snmpcontent.txt
```

* En analysant le contenu de `snmpcontent.txt`, nous avons découvert des informations sensibles, notamment des identifiants valides :
  * **Utilisateur** : `daniel`
  * **Mot de passe** : `HotelBabylon23`

<figure><img src="../../.gitbook/assets/image (2540).png" alt=""><figcaption></figcaption></figure>

Avec les informations récupérées, nous avons établi une connexion SSH à la machine cible :

```bash
ssh daniel@10.10.11.136
```

<figure><img src="../../.gitbook/assets/image (2541).png" alt=""><figcaption></figcaption></figure>
