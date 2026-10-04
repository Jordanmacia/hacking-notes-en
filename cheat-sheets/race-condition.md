---
title: Race Condition
description: >-
  Concurrent-request workflows for duplicate actions, redemption limits, idempotency keys, and state verification.
icon: diagram-project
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

# Race Condition

## Race Condition — Cheat Sheet

{% hint style="info" %}
**What is Race Condition?**

A race condition occurs when overlapping operations violate a rule that would hold if each operation completed alone. The key evidence is an invalid final state, such as duplicate redemption or excess allocation, rather than simultaneous successful status codes.
{% endhint %}

<details open>

<summary>Baselines and Outcomes</summary>

{% code title="Capture a single redemption" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/coupons/redeem' -b session.txt --data 'code=RACE_TEST'
```
{% endcode %}

Use a fresh test coupon and record the expected balance, redemption count, and response.

{% code title="Read the resulting state" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/account/balance' -b session.txt
```
{% endcode %}

Confirm final state through an independent read. Response bodies may be optimistic or stale.

{% code title="Compare sequential duplication" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/coupons/redeem' -b session.txt --data 'code=RACE_TEST'
curl -i 'https://app.example/api/coupons/redeem' -b session.txt --data 'code=RACE_TEST'
```
{% endcode %}

Sequential rejection establishes the intended rule before a concurrent test.

</details>

<details open>

<summary>Concurrent Submission</summary>

{% code title="Release a small burst together" overflow="wrap" %}
```python
import threading
from concurrent.futures import ThreadPoolExecutor
import requests

workers = 4
barrier = threading.Barrier(workers)
def send(i):
    barrier.wait()
    r = requests.post("https://app.example/api/coupons/redeem",
        cookies={"session": "SESSION"}, data={"code": "RACE_TEST"}, timeout=10)
    return i, r.status_code, r.text
with ThreadPoolExecutor(max_workers=workers) as pool:
    print(list(pool.map(send, range(workers))))
```
{% endcode %}

This is approximate thread synchronization, not a guaranteed last-byte or single-packet technique.

{% code title="Queue parallel requests in a proxy" overflow="wrap" %}
```text
Burp Repeater:
Add equivalent requests to one group.
Select parallel send for the group.
Compare response order and the final account state.
```
{% endcode %}

Tool options depend on version and protocol. Reset the test fixture between runs.

{% code title="Compare independent sessions" overflow="wrap" %}
```text
Request A: session=SESSION_A, resource=TEST_RESOURCE
Request B: session=SESSION_B, resource=TEST_RESOURCE
```
{% endcode %}

Session locking can hide a resource-level race. Use two accounts allowed to access the same test resource.

</details>

<details open>

<summary>Idempotency and Multi-Step State</summary>

{% code title="Repeat a fixed idempotency key" overflow="wrap" %}
```bash
curl -i 'https://app.example/api/test-orders' -b session.txt -H 'Idempotency-Key: race-marker-1' --data 'item=TEST_ITEM'
```
{% endcode %}

Concurrent requests with the same key should resolve to one operation when the API promises idempotency.

{% code title="Compare distinct idempotency keys" overflow="wrap" %}
```text
Idempotency-Key: race-marker-1
Idempotency-Key: race-marker-2
```
{% endcode %}

Different keys test the underlying business constraint; idempotency is not a substitute for inventory or redemption checks.

{% code title="Identify a time-of-check/time-of-use gap" overflow="wrap" %}
```text
Check remaining allocation -> reserve allocation -> persist ownership
Check token unused -> perform action -> mark token used
```
{% endcode %}

Map shared state and the lock or transaction boundary before choosing requests.

{% code title="Record reproducible evidence" overflow="wrap" %}
```text
Fixture ID, starting state, request count, concurrency method,
response timestamps, final state, number of repeatable reproductions
```
{% endcode %}

A delay or one unusual response is insufficient; confirm the violated invariant.

</details>
