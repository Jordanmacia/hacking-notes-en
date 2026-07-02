from __future__ import annotations

import hashlib
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"


DIR_MAP = {
    "injection-sql": "sql-injection",
    "tests-dapi": "api-testing",
    "attaques-llm-web": "llm-web-attacks",
    "pollution-de-prototype": "prototype-pollution",
    "query-smuggling": "request-smuggling",
    "cache-disillusionment": "web-cache-deception",
    "directory-traversal": "path-traversal",
    "uploading-files": "file-upload",
    "injection-nosql": "nosql-injection",
}


FRENCHISH = re.compile(
    r"(contournement|controle|dacces|donnees|utilisateur|utilisateurs|parametre|requete|aveugle|"
    r"mots?-de-passe|mot-de-passe|reinitialisation|vulnerabilite|en-tete|cote|chaine|delai|"
    r"sortie|fichiers|televersement|lecture|divulgation|empoisonnement|securise|avec|sans|dans|"
    r"pour|par-|du-|de-|des-|une-|un-|le-|la-|les-|dun|dune|basee|attaque-union|tromper|"
    r"deserialisation|exploitation-de|pollution-de|tests-dapi|attaques-llm-web|injection-sql)",
    re.I,
)


TRANSLATIONS = {
    "bscp-certification-guide-pratique": "bscp-certification-practical-guide",
    "contournement-du-controle-dacces-base-sur-la-methode-http": "bypassing-access-control-based-on-http-method",
    "contournement-du-controle-dacces-base-sur-lurl": "bypassing-url-based-access-control",
    "controle-dacces-base-sur-len-tete-referer": "access-control-based-on-the-referer-header",
    "filtrage-de-donnees-lors-dune-redirection-avec-id-controle-par-parametre": "data-filtering-during-redirection-with-parameter-controlled-id",
    "filtration-du-mot-de-passe-via-un-id-controle-par-parametre": "password-filtering-via-parameter-controlled-id",
    "fonctionnalite-dadministration-avec-url-imprevisible": "admin-functionality-with-unpredictable-url",
    "fonctionnalite-dadministration-non-protegee": "unprotected-admin-functionality",
    "id-utilisateur-controle-par-parametre-guid-imprevisible": "user-id-controlled-by-parameter-unpredictable-guid",
    "id-utilisateur-controle-par-parametre": "user-id-controlled-by-parameter",
    "modification-du-role-dans-le-profil-utilisateur": "changing-the-role-in-the-user-profile",
    "processus-multi-etapes-sans-controle-dacces": "multi-step-process-without-access-control",
    "references-directes-non-securisees-aux-objets": "insecure-direct-references-to-objects",
    "role-utilisateur-controle-par-un-parametre": "user-role-controlled-by-a-parameter",
    "decouverte-et-exploitation-dun-endpoint-api-non-utilise": "discovery-and-exploitation-of-an-unused-api-endpoint",
    "exploitation-dun-endpoint-a-laide-de-la-documentation": "exploiting-an-api-endpoint-using-documentation",
    "pollution-de-parametres-cote-serveur-dans-la-query-string": "server-side-parameter-pollution-in-query-string",
    "pollution-de-parametres-dans-une-url-rest-cote-serveur": "server-side-parameter-pollution-in-rest-url",
    "2fa-bypass-par-attaque-de-force-brute": "2fa-bypass-via-brute-force",
    "brute-forcage-dun-cookie-de-session-persistante": "brute-forcing-a-stay-logged-in-cookie",
    "bypass-simple-dune-authentification-a-deux-facteurs-2fa": "simple-2fa-bypass",
    "cracking-offline-de-mots-de-passe": "offline-password-cracking",
    "empoisonnement-du-reset-de-mot-de-passe-via-un-middleware": "password-reset-poisoning-via-middleware",
    "enumeration-de-nom-dutilisateur-par-verrouillage-de-compte": "username-enumeration-via-account-lock",
    "enumeration-de-noms-dutilisateur-via-reponses-subtilement-differentes": "username-enumeration-via-subtly-different-responses",
    "enumeration-dutilisateurs-par-temps-de-reponse": "username-enumeration-via-response-timing",
    "enumeration-dutilisateurs-via-des-reponses-differentes": "username-enumeration-via-different-responses",
    "force-brute-du-mot-de-passe-via-la-fonctionnalite-de-changement-de-mot-de-passe": "password-brute-force-via-password-change",
    "logique-de-2fa-cassee": "broken-2fa-logic",
    "logique-defaillante-dans-la-reinitialisation-de-mot-de-passe": "flawed-password-reset-logic",
    "protection-brisee-blocage-base-sur-ladresse-ip": "broken-brute-force-protection-ip-block",
    "protection-cassee-plusieurs-identifiants-par-requete": "broken-brute-force-protection-multiple-credentials-per-request",
    "confiance-excessive-cote-client": "excessive-trust-in-client-side-controls",
    "contournement-dauthentification-via-oracle-de-chiffrement": "authentication-bypass-via-encryption-oracle",
    "contournement-des-controles-dacces-par-parsing-incoherent-des-adresses-e-mail": "bypassing-access-controls-by-inconsistent-email-parsing",
    "contournement-par-machine-a-etats-defaillante": "bypassing-flawed-state-machine",
    "controles-de-securite-incoherents": "inconsistent-security-controls",
    "echec-logique-de-bas-niveau": "low-level-logic-flaw",
    "faille-logique-permettant-de-generer-de-largent-infini": "logic-flaw-to-generate-infinite-money",
    "gestion-incoherente-des-entrees-exceptionnelles": "inconsistent-handling-of-exceptional-input",
    "isolement-faible-sur-un-endpoint-a-double-usage": "weak-isolation-on-dual-use-endpoint",
    "regles-metier-mal-appliquees": "flawed-business-rules",
    "validation-insuffisante-du-flux-de-travail": "insufficient-workflow-validation",
    "vulnerabilite-logique-de-haut-niveau": "high-level-logic-vulnerability",
    "empoisonnement-de-cache-cible-via-un-header-inconnu": "targeted-cache-poisoning-via-unknown-header",
    "empoisonnement-du-cache-avec-plusieurs-en-tetes": "web-cache-poisoning-with-multiple-headers",
    "empoisonnement-du-cache-avec-un-en-tete-non-indexe": "web-cache-poisoning-with-unkeyed-header",
    "empoisonnement-du-cache-interne": "internal-cache-poisoning",
    "empoisonnement-du-cache-pour-exploiter-une-xss-dom-avec-cache-strict": "cache-poisoning-to-exploit-dom-xss-with-strict-cache",
    "empoisonnement-du-cache-via-un-parametre-de-requete-non-indexe": "web-cache-poisoning-via-unkeyed-query-parameter",
    "empoisonnement-du-cache-via-une-query-string-non-indexee": "web-cache-poisoning-via-unkeyed-query-string",
    "empoisonnement-du-cache-via-une-requete-get-anormale": "web-cache-poisoning-via-fat-get-request",
    "injection-dans-la-cle-de-cache": "cache-key-injection",
    "normalisation-durl": "url-normalization",
    "poisoning-avec-cookie-non-indexe": "web-cache-poisoning-with-unkeyed-cookie",
    "clickjacking-avec-script-anti-frame": "clickjacking-with-frame-buster-script",
    "clickjacking-basique-avec-protection-csrf": "basic-clickjacking-with-csrf-protection",
    "clickjacking-champs-de-formulaire-preremplis-via-parametre-durl": "clickjacking-with-prefilled-form-inputs",
    "clickjacking-en-plusieurs-etapes": "multistep-clickjacking",
    "exploitation-clickjacking-pour-declencher-une-xss-dom": "clickjacking-to-trigger-dom-xss",
    "injection-de-commandes-a-laveugle-avec-delai-temporel": "blind-command-injection-with-time-delay",
    "injection-de-commandes-aveugle-avec-exfiltration-oob": "blind-command-injection-with-oob-exfiltration",
    "injection-de-commandes-aveugle-avec-interaction-oob": "blind-command-injection-with-oob-interaction",
    "injection-de-commandes-cas-simple": "simple-command-injection",
    "injection-de-commandes-os-aveugle-avec-redirection-de-sortie": "blind-os-command-injection-with-output-redirection",
    "cors-avec-protocoles-non-securises-de-confiance": "cors-with-trusted-insecure-protocols",
    "cors-origine-null-consideree-comme-fiable": "cors-null-origin-trusted",
    "cors-reflexion-basique-de-lorigine": "cors-basic-origin-reflection",
    "bypass-de-samesite-lax-via-rafraichissement-de-cookie": "samesite-lax-bypass-via-cookie-refresh",
    "bypass-samesite-strict-via-domaine-frere-sibling-domain": "samesite-strict-bypass-via-sibling-domain",
    "contournement-samesite-lax-via-override-de-methode": "samesite-lax-bypass-via-method-override",
    "csrf-avec-jeton-lie-a-un-cookie-non-lie-a-la-session": "csrf-token-tied-to-non-session-cookie",
    "csrf-avec-jeton-non-lie-a-la-session": "csrf-token-not-tied-to-session",
    "csrf-avec-validation-du-jeton-selon-la-methode-http": "csrf-token-validation-depends-on-http-method",
    "csrf-avrc-jeton-duplique-dans-un-cookie-double-submit": "csrf-token-duplicated-in-double-submit-cookie",
    "csrf-validation-du-header-referer-si-present": "csrf-referer-validation-depends-on-header-presence",
    "csrf-validation-referer-vulnerable": "csrf-vulnerable-referer-validation",
    "csrf-vulnerabilite-sans-protection": "csrf-vulnerability-with-no-defenses",
    "samesite-strict-contournement-via-redirection-cote-client": "samesite-strict-bypass-via-client-side-redirect",
    "chaine-personnalisee-pour-une-deserialisation-php-gadget-chain": "custom-chain-for-php-deserialization-gadget-chain",
    "deserialisation-java-avec-apache-commons": "java-deserialization-with-apache-commons",
    "deserialisation-phar-avec-chaine-personnalisee": "phar-deserialization-with-custom-chain",
    "deserialisation-php-avec-une-gadget-chain-preconstruite": "php-deserialization-with-prebuilt-gadget-chain",
    "deserialisation-ruby-avec-gadget-documente": "ruby-deserialization-with-documented-gadget-chain",
    "developpement-dune-chaine-de-gadgets-personnalisee-pour-la-deserialisation-java": "developing-custom-gadget-chain-for-java-deserialization",
    "exploitation-via-les-fonctionnalites-de-lapplication": "exploiting-application-functionality",
    "injection-dobjets-arbitraires-en-php": "injecting-arbitrary-objects-in-php",
    "modification-des-types-de-donnees-serialisees": "changing-serialized-data-types",
    "modification-dobjets-serialises": "editing-serialized-objects",
    "bypass-des-filtres-html-par-clobbering-dom": "html-filter-bypass-via-dom-clobbering",
    "manipulation-des-cookies-dom": "dom-cookie-manipulation",
    "redirection-ouverte-basee-sur-le-dom": "dom-based-open-redirection",
    "xss-dom-via-web-messages-et-url-javascript": "dom-xss-via-web-messages-and-javascript-url",
    "analyse-de-structures-de-donnees-non-standard": "analyzing-non-standard-data-structures",
    "decouverte-de-contenu-cache": "discovering-cached-content",
    "acces-a-des-posts-graphql-prives": "accessing-private-graphql-posts",
    "contournement-de-la-protection-bruteforce-rate-limit-via-graphql": "bypassing-graphql-brute-force-rate-limit",
    "exploitation-csrf-via-graphql": "csrf-exploitation-via-graphql",
    "trouver-un-endpoint-cache-graphql": "finding-a-hidden-graphql-endpoint",
    "contournement-dauthentification-via-len-tete-host": "authentication-bypass-via-host-header",
    "empoisonnement-basique-du-mecanisme-de-reinitialisation-de-mot-de-passe": "basic-password-reset-poisoning",
    "empoisonnement-de-la-reinitialisation-de-mot-de-passe-via-dangling-markup": "password-reset-poisoning-via-dangling-markup",
    "empoisonnement-du-cache-web-via-requetes-ambigues": "web-cache-poisoning-via-ambiguous-requests",
    "ssrf-via-parsing-incorrect-de-la-requete": "ssrf-via-incorrect-request-parsing",
    "contournement-de-lauthentification-par-divulgation-dinformations": "authentication-bypass-via-information-disclosure",
    "divulgation-dinformations-via-lhistorique-du-controle-de-versions": "information-disclosure-via-version-control-history",
    "divulgation-du-code-source-via-des-fichiers-de-sauvegarde": "source-code-disclosure-via-backup-files",
    "bypass-de-lauthentification-via-injection-doperateurs-nosql": "authentication-bypass-via-nosql-operator-injection",
    "extraction-de-donnees-via-une-injection-nosql": "data-extraction-via-nosql-injection",
    "bypass-dauthentification-jwt-via-path-traversal-dans-kid": "jwt-authentication-bypass-via-kid-path-traversal",
    "bypass-dauthentification-jwt-via-une-signature-non-verifiee": "jwt-authentication-bypass-via-unverified-signature",
    "bypass-de-lauthentification-jwt-par-confusion-dalgorithme": "jwt-authentication-bypass-via-algorithm-confusion",
    "bypass-de-lauthentification-jwt-par-injection-de-jwk": "jwt-authentication-bypass-via-jwk-injection",
    "bypass-de-lauthentification-jwt-par-injection-du-parametre-jku": "jwt-authentication-bypass-via-jku-parameter-injection",
    "bypass-de-lauthentification-jwt-par-verification-de-signature-defectueuse": "jwt-authentication-bypass-via-flawed-signature-verification",
    "contournement-dauthentification-jwt-par-confusion-dalgorithme-cle-publique-non-exposee": "jwt-authentication-bypass-via-algorithm-confusion-without-public-key",
    "contournement-de-login-via-le-flux-implicite-oauth": "oauth-login-bypass-via-implicit-flow",
    "detournement-de-compte-oauth-via-redirection-uri": "oauth-account-hijacking-via-redirect-uri",
    "csrf-via-oauth": "csrf-via-oauth",
    "ssrf-via-openid": "ssrf-via-openid",
    "vol-de-token-oauth-via-redirection-uri": "oauth-token-theft-via-redirect-uri",
    "vol-de-token-via-page-proxy-open-redirect": "oauth-token-theft-via-open-redirect-proxy-page",
    "bypass-avec-octet-nul": "path-traversal-bypass-with-null-byte",
    "bypass-par-double-decodage-durl": "path-traversal-bypass-via-double-url-decoding",
    "path-traversal-cas-simple": "simple-path-traversal",
    "sequences-de-traversee-bloquees-avec-contournement-par-chemin-absolu": "path-traversal-sequences-stripped-with-absolute-path-bypass",
    "traversee-de-chemin-avec-sequences-non-recursives-supprimees": "path-traversal-with-non-recursive-sequence-stripping",
    "validation-du-debut-du-chemin": "path-start-validation-bypass",
    "contournement-de-filtres-pour-la-prototype-pollution-cote-serveur": "server-side-prototype-pollution-filter-bypass",
    "dom-xss-via-un-vecteur-alternatif-de-prototype-pollution": "dom-xss-via-alternative-prototype-pollution-vector",
    "escalade-de-privileges-par-prototype-pollution-cote-serveur": "privilege-escalation-via-server-side-prototype-pollution",
    "prototype-pollution-cote-client-dans-des-bibliotheques-tierces": "client-side-prototype-pollution-in-third-party-libraries",
    "prototype-pollution-cote-client-via-les-apis-du-navigateur": "client-side-prototype-pollution-via-browser-apis",
    "prototype-pollution-cote-client-via-sanitisation-defectueuse": "client-side-prototype-pollution-via-flawed-sanitization",
    "rce-via-pollution-de-prototype-cote-serveur": "rce-via-server-side-prototype-pollution",
    "xss-dom-via-prototype-pollution-cote-client": "dom-xss-via-client-side-prototype-pollution",
    "contournement-dune-limitation-via-race-condition": "rate-limit-bypass-via-race-condition",
    "exploitation-du-delai-de-reponse-du-serveur": "exploiting-server-side-response-delay",
    "race-condition-dans-la-confirmation-dadresse-email": "race-condition-in-email-address-confirmation",
    "race-condition-sur-un-etat-partiellement-construit": "race-condition-on-partially-constructed-state",
    "bypass-des-controles-dacces-via-le-tunneling-http-2": "access-control-bypass-via-http2-tunneling",
    "bypass-du-front-end-via-smuggling": "front-end-bypass-via-request-smuggling",
    "capture-de-requetes-dautres-utilisateurs": "capturing-other-users-requests",
    "capturer-les-requetes-dautres-utilisateurs": "capturing-other-users-requests",
    "desynchronisation-cote-client-client-side-desync": "client-side-desync",
    "exploiter-http-request-smuggling-pour-contourner-la-securite-front-end": "http-request-smuggling-to-bypass-front-end-security",
    "exploiter-http-request-smuggling-pour-reveler-la-reecriture-front-end": "http-request-smuggling-to-reveal-front-end-rewrite",
    "exploiter-http-request-smuggling-pour-voler-des-requetes-dautres-utilisateurs": "http-request-smuggling-to-steal-other-users-requests",
    "exploiter-http2-request-smuggling-via-downgrade-crlf": "http2-request-smuggling-via-crlf-downgrade",
    "exploiter-le-request-smuggling-pour-livrer-une-xss-reflechie": "request-smuggling-to-deliver-reflected-xss",
    "request-smuggling-confirmation-cl.te-via-reponses-differentielles": "confirming-cl-te-request-smuggling-via-differential-responses",
    "request-smuggling-confirmation-te.cl-via-reponses-differentielles": "confirming-te-cl-request-smuggling-via-differential-responses",
    "splitting-http-2-par-injection-crlf": "http2-splitting-via-crlf-injection",
    "vulnerabilite-basique-cl.te": "basic-cl-te-request-smuggling",
    "vulnerabilite-te.cl-smuggling-http-request": "basic-te-cl-request-smuggling",
    "attaque-union-extraire-des-donnees-dautres-tables": "union-attack-retrieving-data-from-other-tables",
    "attaque-union-extraire-plusieurs-valeurs-dans-une-seule-colonne": "union-attack-retrieving-multiple-values-in-a-single-column",
    "attaque-union-trouver-la-colonne-compatible-texte": "union-attack-finding-a-text-compatible-column",
    "bypass-de-login-par-injection-sql": "sql-injection-login-bypass",
    "contournement-des-filtres-avec-codage-xml-dans-les-injections-sql": "sql-injection-filter-bypass-via-xml-encoding",
    "determination-du-nombre-de-colonnes-attaque-union": "union-attack-determining-number-of-columns",
    "enumeration-de-bases-de-donnees-non-oracle": "database-enumeration-on-non-oracle-databases",
    "enumeration-de-la-base-de-donnees-oracle": "database-enumeration-on-oracle",
    "exfiltration-de-donnees-via-canal-oob-en-injection-sql": "sql-injection-data-exfiltration-via-oob-channel",
    "identification-du-sgbd-et-de-sa-version-mysql-mssql-postgresql": "identifying-dbms-version-mysql-mssql-postgresql",
    "identification-du-sgbd-et-de-sa-version-oracle": "identifying-oracle-dbms-version",
    "injection-sql-aveugle-a-reponses-conditionnelles": "blind-sql-injection-with-conditional-responses",
    "injection-sql-aveugle-interaction-out-of-band-oob": "blind-sql-injection-with-oob-interaction",
    "injection-sql-aveugle-par-delai-exfiltration": "blind-sql-injection-with-time-delay-and-exfiltration",
    "injection-sql-aveugle-par-delais-time-based": "time-based-blind-sql-injection",
    "injection-sql-aveugle-par-erreurs-conditionnelles": "blind-sql-injection-with-conditional-errors",
    "injection-sql-basee-sur-des-erreurs-visibles": "visible-error-based-sql-injection",
    "injection-sql-dans-la-clause-where": "sql-injection-in-where-clause",
    "bypass-ssrf-via-redirection-ouverte": "ssrf-bypass-via-open-redirection",
    "ssrf-a-laveugle-avec-detection-out-of-band": "blind-ssrf-with-out-of-band-detection",
    "ssrf-avec-filtrage-base-sur-une-liste-blanche": "ssrf-with-whitelist-based-filter",
    "ssrf-avec-filtre-base-sur-une-blacklist": "ssrf-with-blacklist-based-filter",
    "ssrf-aveugle-exploite-via-shellshock": "blind-ssrf-exploited-via-shellshock",
    "ssrf-basique-contre-le-serveur-local": "basic-ssrf-against-local-server",
    "ssrf-de-base-contre-systeme-interne": "basic-ssrf-against-internal-system",
    "injection-de-template-cote-serveur-basique-ruby": "basic-server-side-template-injection-ruby",
    "ssti-avec-exploit-personnalise": "ssti-with-custom-exploit",
    "ssti-avec-filtrage-dinformations-via-des-objets-utilisateur-python": "ssti-information-disclosure-via-python-user-objects",
    "ssti-basique-en-contexte-de-code-python": "basic-ssti-in-python-code-context",
    "ssti-dans-un-environnement-sandbox": "ssti-in-sandboxed-environment",
    "ssti-dans-un-langage-inconnu-avec-un-exploit-documente-node": "ssti-in-unknown-language-with-documented-node-exploit",
    "ssti-utilisant-la-documentation-du-moteur-java": "ssti-using-java-template-engine-documentation",
    "tromper-le-cache-avec-des-delimiteurs-dans-le-chemin": "web-cache-deception-with-path-delimiters",
    "tromper-le-cache-par-manipulation-de-chemins": "web-cache-deception-by-path-manipulation",
    "tromper-le-cache-via-la-normalisation-cote-serveur-de-cache": "web-cache-deception-via-cache-server-normalization",
    "tromper-le-cache-via-la-normalisation-cote-serveur-dorigine": "web-cache-deception-via-origin-server-normalization",
    "tromperie-du-cache-avec-des-regles-de-correspondance-exacte": "web-cache-deception-with-exact-match-rules",
    "detournement-de-websocket-inter-sites": "cross-site-websocket-hijacking",
    "manipulation-de-messages-websocket": "websocket-message-manipulation",
    "manipulation-du-handshake-websocket": "websocket-handshake-manipulation",
    "capture-de-mots-de-passe-via-xss": "password-capture-via-xss",
    "evasion-du-sandbox-angularjs-avec-csp": "angularjs-sandbox-escape-with-csp",
    "evasion-du-sandbox-angularjs-sans-chaines": "angularjs-sandbox-escape-without-strings",
    "vol-de-cookies-via-xss": "cookie-theft-via-xss",
    "xss-avec-csp-et-technique-de-contournement": "xss-with-csp-bypass",
    "xss-avec-evenements-et-attributs-href-bloques": "xss-with-blocked-events-and-href-attributes",
    "xss-dans-un-template-literal-avec-caracteres-unicode-echappes": "xss-in-template-literal-with-escaped-unicode",
    "xss-dans-une-chaine-javascript-avec-apostrophe-et-antislash-echappes": "xss-in-javascript-string-with-escaped-single-quote-and-backslash",
    "xss-dans-une-chaine-js-chevrons-encodes-guillemets-doubles-encodes-et-apostrophe-echappee": "xss-in-javascript-string-with-encoded-angle-brackets-and-quotes",
    "xss-dans-une-url-javascript-avec-caracteres-limites": "xss-in-javascript-url-with-limited-characters",
    "xss-dom-avec-document.write-a-linterieur-dun-select": "dom-xss-with-document-write-inside-select",
    "xss-dom-avec-innerhtml-et-location.search": "dom-xss-with-innerhtml-and-location-search",
    "xss-dom-avec-jquery-et-evenement-hashchange": "dom-xss-with-jquery-hashchange-event",
    "xss-dom-dans-angularjs-chevrons-et-guillemets-encodes": "dom-xss-in-angularjs-with-encoded-angle-brackets-and-quotes",
    "xss-dom-dans-lattribut-href-avec-jquery-et-location.search": "dom-xss-in-href-attribute-with-jquery-location-search",
    "xss-dom-document.write-avec-location.search": "dom-xss-document-write-with-location-search",
    "xss-dom-reflechi": "reflected-dom-xss",
    "xss-dom-stocke": "stored-dom-xss",
    "xss-pour-contourner-les-defenses-csrf": "xss-to-bypass-csrf-defenses",
    "xss-reflechi-avec-seulement-des-balises-personnalisees": "reflected-xss-with-custom-tags-only",
    "xss-reflechi-balises-svg-autorisees": "reflected-xss-with-svg-tags-allowed",
    "xss-reflechi-dans-du-html-sans-encodage": "reflected-xss-in-html-without-encoding",
    "xss-reflechi-dans-la-balise-canonical": "reflected-xss-in-canonical-link-tag",
    "xss-reflechi-dans-le-html-avec-balises-bloquees": "reflected-xss-in-html-with-blocked-tags",
    "xss-reflechi-dans-un-attribut-avec-les-chevrons-encodes": "reflected-xss-in-attribute-with-encoded-angle-brackets",
    "xss-reflechi-dans-une-chaine-javascript-chevrons-html-encodes": "reflected-xss-in-javascript-string-with-encoded-angle-brackets",
    "xss-reflechi-protege-par-une-csp-tres-stricte-attaque-par-balisage-suspendu": "reflected-xss-protected-by-strict-csp-with-dangling-markup",
    "xss-stocke-contexte-html-sans-encodage": "stored-xss-in-html-context-without-encoding",
    "xss-stocke-dans-href-dune-ancre-avec-guillemets-encodes": "stored-xss-in-anchor-href-with-encoded-quotes",
    "xss-stocke-dans-onclick-avec-encodage-complet": "stored-xss-in-onclick-with-full-encoding",
    "xinclude-lecture-de-fichiers": "xinclude-file-read",
    "xxe-aveugle-avec-interaction-out-of-band": "blind-xxe-with-out-of-band-interaction",
    "xxe-aveugle-entites-de-parametres-xml-oob": "blind-xxe-with-out-of-band-parameter-entities",
    "xxe-aveugle-exfiltration-via-dtd-externe": "blind-xxe-exfiltration-via-external-dtd",
    "xxe-aveugle-filtrage-de-donnees-via-messages-derreur": "blind-xxe-data-exfiltration-via-error-messages",
    "xxe-pour-lire-des-fichiers-avec-des-entites-externes": "xxe-to-read-files-using-external-entities",
    "xxe-pour-realiser-des-attaques-ssrf": "xxe-to-perform-ssrf-attacks",
    "xxe-reutilisation-dune-dtd-locale-pour-extraire-des-donnees": "xxe-reusing-local-dtd-to-extract-data",
    "xxe-via-televersement-dimage-malveillante": "xxe-via-malicious-image-upload",
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def normalized_content(path: Path) -> str:
    text = read(path)
    text = re.sub(r"^---.*?---\s*", "", text, flags=re.S)
    return re.sub(r"\s+", " ", text).strip().lower()


def content_hash(path: Path) -> str:
    return hashlib.sha1(normalized_content(path).encode()).hexdigest()


def h1_slug(path: Path) -> str:
    text = read(path)
    match = re.search(r"(?m)^#\s+(.+?)\s*$", text)
    if not match:
        return path.stem
    title = match.group(1)
    title = re.sub(r"\s*-\s*(PortSwigger|Web Security|Lab|Writeup)\s*$", "", title, flags=re.I)
    slug = title.lower().replace("&", " and ")
    slug = re.sub(r"[^a-z0-9]+", "-", slug).strip("-")
    slug = re.sub(r"-+", "-", slug)
    return slug or path.stem


def target_for(path: Path) -> Path:
    rel = path.relative_to(WEB)
    parts = list(rel.parts)
    if path.name == "README.md":
        if len(parts) == 1:
            return path
        parts[0] = DIR_MAP.get(parts[0], parts[0])
        return WEB.joinpath(*parts)
    if len(parts) == 1:
        stem = TRANSLATIONS.get(path.stem)
        if stem is None and FRENCHISH.search(path.stem):
            stem = h1_slug(path)
        if stem is None:
            stem = path.stem
        return WEB / f"{stem}{path.suffix}"
    folder = DIR_MAP.get(parts[0], parts[0])
    stem = TRANSLATIONS.get(path.stem)
    if stem is None and (FRENCHISH.search(path.stem) or folder != parts[0]):
        stem = h1_slug(path)
    if stem is None:
        stem = path.stem
    return WEB / folder / f"{stem}{path.suffix}"


def git_mv_or_delete(src: Path, dst: Path, replacements: dict[str, str], deleted: list[str], moved: list[str]) -> None:
    old_rel = src.relative_to(ROOT).as_posix()
    new_rel = dst.relative_to(ROOT).as_posix()
    replacements[old_rel] = new_rel
    replacements[src.name] = dst.name
    replacements[src.stem] = dst.stem
    if src == dst:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        if content_hash(src) == content_hash(dst):
            subprocess.run(["git", "rm", "-f", old_rel], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
            deleted.append(old_rel)
            return
        base = dst.with_suffix("")
        suffix = dst.suffix
        i = 2
        candidate = Path(f"{base}-{i}{suffix}")
        while candidate.exists():
            i += 1
            candidate = Path(f"{base}-{i}{suffix}")
        dst = candidate
        new_rel = dst.relative_to(ROOT).as_posix()
        replacements[old_rel] = new_rel
    subprocess.run(["git", "mv", old_rel, new_rel], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    moved.append(f"{old_rel} -> {new_rel}")


def update_references(replacements: dict[str, str]) -> None:
    # Longest first avoids partial route rewrites.
    items = sorted(replacements.items(), key=lambda kv: len(kv[0]), reverse=True)
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts or "node_modules" in path.parts:
            continue
        text = read(path)
        original = text
        for old, new in items:
            text = text.replace(old, new)
        text = text.replace("`n`n<figure", "\n\n<figure")
        text = text.replace("injection-SQL", "sql-injection")
        text = text.replace("injection-NoSQL", "nosql-injection")
        text = text.replace("OAuth-authentication", "oauth-authentication")
        if text != original:
            write(path, text)


def remove_empty_dirs() -> None:
    for path in sorted(WEB.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if path.is_dir() and not any(path.iterdir()):
            path.rmdir()


def main() -> None:
    replacements: dict[str, str] = {
        f"web/{old}": f"web/{new}" for old, new in DIR_MAP.items()
    }
    replacements.update(DIR_MAP)
    deleted: list[str] = []
    moved: list[str] = []

    candidates = []
    for path in sorted(WEB.rglob("*.md"), key=lambda p: len(p.relative_to(WEB).parts), reverse=True):
        dst = target_for(path)
        if dst != path:
            candidates.append((path, dst))

    for src, dst in candidates:
        if src.exists():
            git_mv_or_delete(src, dst, replacements, deleted, moved)

    update_references(replacements)
    remove_empty_dirs()
    print(f"MOVED {len(moved)}")
    print(f"DELETED_DUPLICATES {len(deleted)}")
    for item in moved[:200]:
        print(f"MOVE {item}")
    for item in deleted[:200]:
        print(f"DELETE {item}")


if __name__ == "__main__":
    main()
