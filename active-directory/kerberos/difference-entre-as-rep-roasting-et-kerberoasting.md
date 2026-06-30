---
icon: ticket
---

# Différence entre AS-REP Roasting et Kerberoasting

| Technique       | Cible                              | Condition                  | Authentification requise | Donnée récupérée   |
| --------------- | ---------------------------------- | -------------------------- | ------------------------ | ------------------ |
| AS-REP Roasting | Utilisateurs sans préauth Kerberos | `DONT_REQ_PREAUTH` activé  | Non, dans certains cas   | AS-REP chiffré     |
| Kerberoasting   | Comptes avec SPN                   | Compte de service avec SPN | Oui, généralement        | Ticket TGS chiffré |
