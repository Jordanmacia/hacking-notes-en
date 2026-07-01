---
description: >-
  Insecure deserialization, serialized object tampering, gadget chains, PHAR, Java, PHP, Ruby, and object injection.
icon: box-open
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
# Deserialization

Deserialization notes for PortSwigger Web Security Academy labs, focused on practical testing steps, Burp Suite validation, payload behavior, and exploitation workflow.

## Keywords

Insecure deserialization, serialized object tampering, gadget chains, PHAR, Java, PHP, Ruby, and object injection.

## Testing Workflow

1. Identify the vulnerable feature and the relevant request, parameter, header, cookie, or browser-side sink.
2. Reproduce the behavior in Burp Suite with a minimal payload before escalating the attack.
3. Validate impact with a clear proof of concept, such as account access, data disclosure, code execution, SSRF, or state change.
4. Keep payloads, URLs, tokens, and lab credentials unchanged while documenting the exploitation path.

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="changing-serialized-data-types.md">Changing Serialized Data Types</a></td></tr><tr><td><a href="custom-string-for-php-deserialization-gadget-chain.md">Custom String for Php Deserialization Gadget Chain</a></td></tr><tr><td><a href="deserialisation-java-avec-apache-commons.md">Java Deserialization with Apache Commons</a></td></tr><tr><td><a href="deserialisation-phar-avec-chaine-personnalisee.md">PHAR Deserialization with Customized Chain</a></td></tr><tr><td><a href="deserialisation-php-avec-une-gadget-chain-preconstruite.md">Deserialization Php with a Pre-built Gadget Chain</a></td></tr><tr><td><a href="deserialisation-ruby-avec-gadget-documente.md">Ruby Deserialization with Document Gadget</a></td></tr><tr><td><a href="developing-a-custom-gadget-chain-for-java-deserialization.md">Developing a Custom Gadget Chain for Java Deserialization</a></td></tr><tr><td><a href="developpement-dune-chaine-de-gadgets-personnalisee-pour-la-deserialisation-java.md">Development of a Customised Gadgets Chain for Java Deserialization</a></td></tr><tr><td><a href="editing-serialized-objects.md">Editing Serialized Objects</a></td></tr><tr><td><a href="exploitation-via-les-fonctionnalites-de-lapplication.md">Exploitation via Application Functionality</a></td></tr><tr><td><a href="injecting-arbitrary-objects-in-php.md">Injecting Arbitrary Objects in Php</a></td></tr><tr><td><a href="injection-dobjets-arbitraires-en-php.md">Injection of Arbitrary Objects in Php</a></td></tr><tr><td><a href="java-deserialization-with-apache-commons.md">Java Deserialization with Apache Commons</a></td></tr><tr><td><a href="modification-des-types-de-donnees-serialisees.md">Modification of Serialised Data Types</a></td></tr><tr><td><a href="modification-dobjets-serialises.md">Modification of Serialised Objects</a></td></tr><tr><td><a href="operation-via-application-functionalities.md">Operation via Application Functionalities</a></td></tr><tr><td><a href="phar-deserialization-with-custom-string.md">PHAR Deserialization with Custom String</a></td></tr><tr><td><a href="php-deserialization-with-a-prebuilt-gadget-chain.md">Php Deserialization with a Prebuilt Gadget Chain</a></td></tr><tr><td><a href="ruby-deserialization-with-documented-gadget.md">Ruby Deserialization with Documented Gadget</a></td></tr><tr><td><a href="chaine-personnalisee-pour-une-deserialisation-php-gadget-chain.md">Customize String for Php Gadget Chain Deserialization</a></td></tr></tbody></table>
