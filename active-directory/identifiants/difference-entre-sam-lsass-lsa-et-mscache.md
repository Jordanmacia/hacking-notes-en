---
icon: key
---

# Différence entre SAM, LSASS, LSA et MSCache

| Élément | Rôle                            | Contenu principal                                           |
| ------- | ------------------------------- | ----------------------------------------------------------- |
| SAM     | Base locale des comptes Windows | Hashes des comptes locaux                                   |
| LSASS   | Processus de sécurité Windows   | Sessions, tokens, secrets en mémoire                        |
| LSA     | Autorité de sécurité locale     | Gestion de l’authentification et des politiques de sécurité |
| MSCache | Cache des connexions domaine    | Hashes cache de comptes de domaine                          |
