---
icon: magnifying-glass
---

# Scan réseau manuel

{% hint style="info" %}
Ce document détaille des techniques de scan réseau manuel sans outils automatisés comme Nmap. Vous apprendrez à utiliser des commandes simples et efficaces (comme `/dev/tcp`, `ping`, `netcat`, etc.) pour identifier des hôtes actifs, vérifier l'ouverture de ports, et diagnostiquer les services sur un réseau. Idéal pour comprendre les bases du diagnostic réseau et personnaliser vos analyses selon vos besoins.
{% endhint %}

## Port spécifique (HTTP - port 80)

```bash
echo '' > /dev/tcp/192.168.1.1/80 && echo "[+] HTTP Open" || echo "[-] HTTP Closed"
```

## Plusieurs ports (SSH, HTTP, HTTPS)

Une commande simple pour tester une liste de ports :

```bash
for port in 22 80 443; do
  echo '' > /dev/tcp/192.168.1.1/$port && echo "[+] Port $port Open" || echo "[-] Port $port Closed"
done
```

## Liste d'IP et d'un port unique

Pour vérifier si un port donné (par exemple, 22) est ouvert sur plusieurs IP :

```bash
for ip in 192.168.1.1 192.168.1.2 192.168.1.3; do
  echo '' > /dev/tcp/$ip/22 && echo "[+] SSH Open on $ip" || echo "[-] SSH Closed on $ip"
done
```

## Boucle pour scanner une plage de ports

Pour scanner les ports d'une machine sur une plage spécifique :

```bash
for port in {20..30}; do
  echo '' > /dev/tcp/192.168.1.1/$port && echo "[+] Port $port Open" || echo "[-] Port $port Closed"
done
```

## Service sur plusieurs IP et ports

Pour tester un ensemble d'IP et plusieurs ports :

```bash
for ip in 192.168.1.1 192.168.1.2; do
  for port in 80 443 8080; do
    echo '' > /dev/tcp/$ip/$port && echo "[+] $ip:$port Open" || echo "[-] $ip:$port Closed"
  done
done
```

## Script avancé pour diagnostiquer un réseau

Créer un petit script pour scanner des ports sur une cible et sauvegarder les résultats dans un fichier :

```bash
#!/bin/bash

target="192.168.1.1"
output="scan_results.txt"

echo "Scanning $target..." > $output
for port in {1..1024}; do
  if echo '' > /dev/tcp/$target/$port 2>/dev/null; then
    echo "[+] Port $port Open" | tee -a $output
  else
    echo "[-] Port $port Closed" >> $output
  fi
done
echo "Scan completed. Results saved in $output."
```
