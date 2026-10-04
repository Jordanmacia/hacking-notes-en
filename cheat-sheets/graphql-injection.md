---
title: GraphQL Injection
description: >-
  GraphQL schema discovery, variable-driven requests, resolver authorization, aliases, and input-context probes.
icon: tower-broadcast
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# GraphQL Injection

## GraphQL Injection — Cheat Sheet

{% hint style="info" %}
**What is GraphQL Injection?**

GraphQL exposes a typed query language that resolves fields through application code. Security flaws often lie in resolver authorization, downstream query construction, or resource limits; GraphQL syntax itself does not turn every supplied string into executable database syntax.
{% endhint %}

<details open>

<summary>Endpoint and Schema</summary>

{% code title="Send a minimal GraphQL request" overflow="wrap" %}
```bash
curl -i 'https://app.example/graphql' -H 'Content-Type: application/json' --data '{"query":"{ __typename }"}'
```
{% endcode %}

A GraphQL-shaped response helps identify the endpoint without enumerating the full schema.

{% code title="Inspect root operation types" overflow="wrap" %}
```graphql
query { __schema { queryType { name } mutationType { name } } }
```
{% endcode %}

Introspection may be disabled. Availability alone is not an authorization bypass.

{% code title="Inspect fields of a known type" overflow="wrap" %}
```graphql
query { __type(name: "Query") { fields { name args { name } } } }
```
{% endcode %}

Use schema-derived names rather than guessing unsupported operations.

</details>

<details open>

<summary>Variables and Authorization</summary>

{% code title="Send object IDs as variables" overflow="wrap" %}
```json
{"query":"query ReadOrder($id: ID!) { order(id: $id) { id note } }","variables":{"id":"ORDER_B"}}
```
{% endcode %}

With account A's session, check whether the resolver returns account B's test object.

{% code title="Check nested resolver access" overflow="wrap" %}
```graphql
query { project(id: "PROJECT_A") { documents { id owner { id email } } } }
```
{% endcode %}

A permitted parent does not automatically authorize every nested field.

{% code title="Compare aliases for two objects" overflow="wrap" %}
```graphql
query { first: order(id: "ORDER_A") { id } second: order(id: "ORDER_B") { id } }
```
{% endcode %}

Aliases can reveal per-field authorization differences. Two aliases do not alone demonstrate rate-limit bypass.

{% code title="Inspect mutation input handling" overflow="wrap" %}
```graphql
mutation { updateProfile(input: {displayName: "graphql-marker"}) { id displayName } }
```
{% endcode %}

Use the actual schema and verify persisted state.

</details>

<details open>

<summary>Downstream Context and Limits</summary>

{% code title="Probe a resolver string boundary" overflow="wrap" %}
```json
{"query":"query Search($q: String!) { search(q: $q) { id } }","variables":{"q":"graphql-marker'"}}
```
{% endcode %}

An apostrophe is a context probe. Errors must be traced to a downstream sink before claiming SQL injection.

{% code title="Compare documented array batching" overflow="wrap" %}
```json
[{"query":"{ __typename }"},{"query":"{ __typename }"}]
```
{% endcode %}

HTTP array batching is an implementation extension, not a feature guaranteed by the GraphQL specification.

{% code title="Measure a small depth increase" overflow="wrap" %}
```graphql
query { viewer { manager { id manager { id } } } }
```
{% endcode %}

Use valid relationships from the schema and modest depth. Review depth, cost, and resolver limits.

{% code title="Compare GET handling" overflow="wrap" %}
```bash
curl -i --get 'https://app.example/graphql' --data-urlencode 'query={ __typename }'
```
{% endcode %}

GET is appropriate for queries; mutations should not execute through GET on compliant GraphQL-over-HTTP implementations.

</details>
