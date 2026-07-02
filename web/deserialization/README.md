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

@@proTECT0@@proTECT1@arTECT@@proTECT2@@proTECT3@@proTECT4@@proTECT5@@proTECT@@proTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@orTECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ort@ortECT@ort@ortECT@ort@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ortECT@ort@ortECT@ortECT

## Labs

<table><thead><tr><th data-type="content-ref"></th></tr></thead><tbody><tr><td><a href="changing-serialized-data-types.md">Changing Serialized Data Types</a></td></tr><tr><td><a href="custom-chain-for-php-deserialization-gadget-chain.md">Custom String for a PHP Deserialization Gadget Chain</a></td></tr><tr><td><a href="custom-string-for-php-deserialization-gadget-chain.md">Custom String for PHP Deserialization Gadget Chain</a></td></tr><tr><td><a href="developing-custom-gadget-chain-for-java-deserialization.md">Developing a Custom Gadget Chain for Java Deserialization</a></td></tr><tr><td><a href="editing-serialized-objects.md">Editing Serialized Objects</a></td></tr><tr><td><a href="exploiting-application-functionality.md">Exploitation via Application Functionality</a></td></tr><tr><td><a href="operation-via-application-functionalities.md">Exploiting Application Functionality</a></td></tr><tr><td><a href="injecting-arbitrary-objects-in-php.md">Injecting Arbitrary Objects in PHP</a></td></tr><tr><td><a href="java-deserialization-with-apache-commons.md">Java Deserialization with Apache Commons</a></td></tr><tr><td><a href="phar-deserialization-with-custom-chain.md">PHAR Deserialization with Customized Chain</a></td></tr><tr><td><a href="php-deserialization-with-prebuilt-gadget-chain.md">PHP Deserialization with a Prebuilt Gadget Chain</a></td></tr><tr><td><a href="ruby-deserialization-with-documented-gadget-chain.md">Ruby Deserialization with a Documented Gadget</a></td></tr><tr><td><a href="ruby-deserialization-with-documented-gadget.md">Ruby Deserialization with Documented Gadget</a></td></tr></tbody></table>
