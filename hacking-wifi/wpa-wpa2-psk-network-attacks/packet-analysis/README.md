---
description: 802.11 packet analysis notes for WPA/WPA2 assessments.
icon: boxes-stacked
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
    visible: false
  actions:
    visible: true
tags:
  - wifi
  - wpa
  - wpa2
  - packet-analysis
  - 802-11
---

# Packet Analysis

These notes explain common 802.11 management frames and how to interpret them during wireless capture review.

## Contents

| Topic | Scope |
| --- | --- |
| [Probe Request Packet Analysis](#probe-request-packet-analysis) | Interpret client discovery frames in packet captures. |
| [Probe Response Packet Analysis](#probe-response-packet-analysis) | Analyze access point responses to wireless discovery requests. |
| [Association Request Packet Analysis](#association-request-packet-analysis) | Inspect client association requests and advertised capabilities. |
| [Association Response Packet Analysis](#association-response-packet-analysis) | Read access point association responses and status codes. |
| [Beacon Packet Analysis](#beacon-packet-analysis) | Decode beacon frames, SSIDs, channels, and security capabilities. |
| [Authentication Packet Analysis](#authentication-packet-analysis) | Interpret 802.11 authentication exchanges in packet captures. |
| [Deauthentication Packet Analysis](#deauthentication-packet-analysis) | Identify deauthentication frames and reason codes. |
| [Disassociation Packet Analysis](#disassociation-packet-analysis) | Analyze disassociation frames and client disconnect behavior. |

## Probe Request Packet Analysis <a href="#probe-request-packet-analysis" id="probe-request-packet-analysis"></a>

### Overview <a href="#probe-request-packet-analysis-overview" id="probe-request-packet-analysis-overview"></a>

A client sends probe requests during active Wi-Fi scanning. It can send them before joining a network. It can also send them while already connected.

These management frames help the client discover nearby access points. The request can name a specific SSID. It can also use a wildcard SSID to request any available network.

Analyze captures from networks you own or are authorized to assess. Probe requests can expose device identifiers and requested network names.

### Observe probes with Airodump-ng <a href="#probe-request-packet-analysis-observe-probes-with-airodump-ng" id="probe-request-packet-analysis-observe-probes-with-airodump-ng"></a>

Run Airodump-ng on the monitor-mode interface:

{% code overflow="wrap" %}
```bash
airodump-ng wlan0mon
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{9EE89EBB-7544-424F-8A2A-E3FD5385777A}.png" alt=""><figcaption></figcaption></figure>

In the **STATION** section, review the **Probes** column. It lists SSIDs requested by observed clients.

An empty value does not rule out probe activity. The client may use a wildcard request. The capture may also miss the frame.

### Filter probe requests <a href="#probe-request-packet-analysis-filter-probe-requests" id="probe-request-packet-analysis-filter-probe-requests"></a>

Probe requests use management-frame subtype `4`. Filter a saved capture with Tshark:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 4" 2>/dev/null
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{FEEAED6B-B9B4-4442-869A-742D892A70F5}.png" alt=""><figcaption></figcaption></figure>

### Inspect a specific client <a href="#probe-request-packet-analysis-inspect-a-specific-client" id="probe-request-packet-analysis-inspect-a-specific-client"></a>

Filter the results by the client source address:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 4 && wlan.sa == AA:BB:CC:DD:EE:FF" 2>/dev/null
```
{% endcode %}

Replace `AA:BB:CC:DD:EE:FF` with the client MAC address from your authorized capture.

### Review packet fields <a href="#probe-request-packet-analysis-review-packet-fields" id="probe-request-packet-analysis-review-packet-fields"></a>

Open a matching frame in Wireshark or use verbose Tshark output:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 4" -V 2>/dev/null
```
{% endcode %}

Review these fields:

* **Source address** identifies the transmitting client.
* **Destination address** is often broadcast during general discovery.
* **SSID** identifies a directed request, or remains empty for a wildcard request.

### Interpret the results <a href="#probe-request-packet-analysis-interpret-the-results" id="probe-request-packet-analysis-interpret-the-results"></a>

A probe request shows a client scanning at that moment. It does not prove a successful connection.

Use timestamps, source addresses, and SSID values to correlate requests. Compare them with beacon, probe response, and association frames in the same capture.

---

## Probe Response Packet Analysis <a href="#probe-response-packet-analysis" id="probe-response-packet-analysis"></a>

### Overview <a href="#probe-response-packet-analysis-overview" id="probe-response-packet-analysis-overview"></a>

An access point sends a probe response after receiving a matching probe request. The response provides network details to the requesting client.

Probe responses can include the SSID, supported rates, channel information, and security capabilities. They help the client decide whether to join the network.

Analyze captures from networks you own or are authorized to assess.

### Filter probe responses <a href="#probe-response-packet-analysis-filter-probe-responses" id="probe-response-packet-analysis-filter-probe-responses"></a>

Probe responses use management-frame subtype `5`. Filter a saved capture with Tshark:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 5" 2>/dev/null
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{EC6A061B-4B45-41D9-B392-397D1B74A4F2}.png" alt=""><figcaption></figcaption></figure>

### Inspect a specific access point <a href="#probe-response-packet-analysis-inspect-a-specific-access-point" id="probe-response-packet-analysis-inspect-a-specific-access-point"></a>

Filter responses by the access point BSSID:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 5 && wlan.bssid == AA:BB:CC:DD:EE:FF" 2>/dev/null
```
{% endcode %}

Replace `AA:BB:CC:DD:EE:FF` with the BSSID from your authorized capture.

### Review packet fields <a href="#probe-response-packet-analysis-review-packet-fields" id="probe-response-packet-analysis-review-packet-fields"></a>

Use verbose output to inspect the response details:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 5" -V 2>/dev/null
```
{% endcode %}

Review these fields:

* **Source address** identifies the responding access point.
* **Destination address** identifies the requesting client.
* **SSID** identifies the network advertised by the response.
* **BSSID** identifies the access point for that network.

### Interpret the results <a href="#probe-response-packet-analysis-interpret-the-results" id="probe-response-packet-analysis-interpret-the-results"></a>

Correlate a probe response with an earlier probe request. Check the client address, timestamps, and SSID.

A response confirms that an access point advertised network information. It does not confirm that the client connected successfully.

Compare these frames with authentication and association traffic in the same capture.

---

## Association Request Packet Analysis <a href="#association-request-packet-analysis" id="association-request-packet-analysis"></a>

An association request is sent by a client when joining an access point. This page shows how to identify these packets and list the client MAC addresses in a capture.

Analyze captures from networks you own or are authorized to assess.

### Filter association requests <a href="#association-request-packet-analysis-filter-association-requests" id="association-request-packet-analysis-filter-association-requests"></a>

The filter `wlan.fc.type_subtype == 0` returns **association requests**. It does not return probe requests:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype==0" 2>/dev/null
```
{% endcode %}

> 2539 11.827060 9e:8c:fb:49:d4:52 → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=3067, FN=0, Flags=........, SSID="ATIC2"\
> 2541 11.831747 9e:8c:fb:49:d4:52 → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=3067, FN=0, Flags=....R..., SSID="ATIC2"\
> 2546 11.846464 9e:8c:fb:49:d4:52 → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=3067, FN=0, Flags=....R..., SSID="ATIC2"\
> 2582 11.940395 9e:8c:fb:49:d4:52 → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=3070, FN=0, Flags=....R..., SSID="ATIC2"\
> 2585 11.945362 9e:8c:fb:49:d4:52 → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=3070, FN=0, Flags=....R..., SSID="ATIC2"\
> 2590 11.961791 9e:8c:fb:49:d4:52 → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=3070, FN=0, Flags=....R..., SSID="ATIC2"\
> 3533 22.271900 9e:8c:fb:49:d4:52 → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=328, FN=0, Flags=........, SSID="ATIC2"\
> 17505 97.427531 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=2458, FN=0, Flags=........, SSID="ATIC2"\
> 17930 98.859721 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=1208, FN=0, Flags=........, SSID="ATIC2"\
> 20307 107.283060 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=3937, FN=0, Flags=........, SSID="ATIC2"\
> 22489 116.717916 9e:8c:fb:49:d4:52 → TpLinkTechno\_62:45:e7 802.11 160 Association Request, SN=881, FN=0, Flags=........, SSID="ATIC2"

<figure><img src="../../../.gitbook/assets/{D18AEEC5-2993-4D88-85C8-69DE6CE2EB6F}.png" alt=""><figcaption></figcaption></figure>

The output shows clients sending association requests to the access point. The `SSID` field identifies the network requested by each client.

### List client MAC addresses <a href="#association-request-packet-analysis-list-client-mac-addresses" id="association-request-packet-analysis-list-client-mac-addresses"></a>

Extract the source address from the association requests. The following command returns each client MAC address once:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype==0" -T fields -e wlan.sa 2>/dev/null | sort -u
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{703EA628-4976-4B61-9813-8D3FB06276EC}.png" alt=""><figcaption></figcaption></figure>

---

## Association Response Packet Analysis <a href="#association-response-packet-analysis" id="association-response-packet-analysis"></a>

An association response is sent after the client submits an association request. This page shows how to identify these packets and review their MAC addresses in a capture.

Analyze captures from networks you own or are authorized to assess.

### Filter association responses <a href="#association-response-packet-analysis-filter-association-responses" id="association-response-packet-analysis-filter-association-responses"></a>

Use subtype `1` to filter association response packets:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype==1" 2>/dev/null
```
{% endcode %}

The results show association response packets.

<figure><img src="../../../.gitbook/assets/{CB69502D-036D-465E-9795-8A68407BA2A9}.png" alt=""><figcaption></figcaption></figure>

### List MAC addresses <a href="#association-response-packet-analysis-list-mac-addresses" id="association-response-packet-analysis-list-mac-addresses"></a>

To list the MAC addresses in the association responses, use:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype==1" -Tfields -e wlan.addr 2>/dev/null | tr ',' '\n' | sort -u
8e:60:c4:67:1c:9f
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{129394E3-5C25-4CAE-8DEF-5DB171355FEF}.png" alt=""><figcaption></figcaption></figure>

---

## Beacon Packet Analysis <a href="#beacon-packet-analysis" id="beacon-packet-analysis"></a>

### Overview <a href="#beacon-packet-analysis-overview" id="beacon-packet-analysis-overview"></a>

Access points periodically broadcast beacon frames. These frames advertise the network to nearby clients.

Beacons can include the SSID, BSSID, supported rates, channel, and security capabilities. A client can use this information before sending a probe or association request.

Analyze captures from networks you own or are authorized to assess.

### Filter beacon frames <a href="#beacon-packet-analysis-filter-beacon-frames" id="beacon-packet-analysis-filter-beacon-frames"></a>

Beacon frames use management-frame subtype `8`. They are commonly broadcast:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 8" 2>/dev/null
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{9231B3F3-1DEB-47B8-962A-A7456EF76B3B}.png" alt=""><figcaption></figcaption></figure>

### Inspect a specific access point <a href="#beacon-packet-analysis-inspect-a-specific-access-point" id="beacon-packet-analysis-inspect-a-specific-access-point"></a>

Filter beacon frames by BSSID:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 8 && wlan.bssid == AA:BB:CC:DD:EE:FF" 2>/dev/null
```
{% endcode %}

Replace `AA:BB:CC:DD:EE:FF` with the BSSID from your authorized capture.

### Review packet fields <a href="#beacon-packet-analysis-review-packet-fields" id="beacon-packet-analysis-review-packet-fields"></a>

Use verbose output to inspect the advertised network details:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 8" -V 2>/dev/null
```
{% endcode %}

Review these fields:

* **BSSID** identifies the broadcasting access point.
* **SSID** identifies the advertised network name.
* **Beacon interval** shows how often the access point advertises.
* **Channel and security information** describe the network configuration.

### Interpret the results <a href="#beacon-packet-analysis-interpret-the-results" id="beacon-packet-analysis-interpret-the-results"></a>

A beacon confirms that an access point advertised at the captured time. It does not confirm that any client joined the network.

An empty SSID field can indicate a hidden network name. Compare beacon frames with probe responses and association traffic to build the full connection sequence.

---

## Authentication Packet Analysis <a href="#authentication-packet-analysis" id="authentication-packet-analysis"></a>

### Overview <a href="#authentication-packet-analysis-overview" id="authentication-packet-analysis-overview"></a>

Authentication frames are part of the 802.11 connection sequence. They usually appear before association requests and association responses.

In a typical WPA/WPA2 connection, the client authenticates at the 802.11 layer, then associates with the access point. The WPA/WPA2 four-way handshake follows association.

Analyze captures from networks you own or are authorized to assess.

### Filter authentication frames <a href="#authentication-packet-analysis-filter-authentication-frames" id="authentication-packet-analysis-filter-authentication-frames"></a>

Authentication frames use management-frame subtype `11`. Filter a saved capture with Tshark:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 11" 2>/dev/null
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{0AD63116-17AC-47A7-8DFB-AAAEB44FB296}.png" alt=""><figcaption></figcaption></figure>

### Example output <a href="#authentication-packet-analysis-example-output" id="authentication-packet-analysis-example-output"></a>

> 22263 114.703031 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2673, FN=0, Flags=....R...\
> 22266 114.709466 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2673, FN=0, Flags=....R...\
> 22269 114.717582 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2673, FN=0, Flags=....R...\
> 22272 114.724416 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2673, FN=0, Flags=....R...\
> 22285 114.756941 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2673, FN=0, Flags=....R...\
> 22293 114.780154 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2673, FN=0, Flags=....R...\
> 22295 114.784290 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2674, FN=0, Flags=........\
> 22297 114.789547 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2674, FN=0, Flags=....R...\
> 22303 114.806150 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2674, FN=0, Flags=....R...\
> 22307 114.816975 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2674, FN=0, Flags=....R...\
> 22320 114.852622 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2674, FN=0, Flags=....R...\
> 22323 114.859488 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2675, FN=0, Flags=....R...\
> 22324 114.861193 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2675, FN=0, Flags=....R...\
> 22327 114.868343 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2675, FN=0, Flags=....R...\
> 22336 114.893840 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2675, FN=0, Flags=....R...\
> 22340 114.903089 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2675, FN=0, Flags=....R...\
> 22344 114.910651 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2675, FN=0, Flags=....R...\
> 22345 114.918244 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2676, FN=0, Flags=....R...\
> 22346 114.921532 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2676, FN=0, Flags=....R...\
> 22347 114.925145 8e:60:c4:67:1c:9f → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=2676, FN=0, Flags=....R...\
> 22485 116.713719 9e:8c:fb:49:d4:52 → TpLinkTechno\_62:45:e7 802.11 65 Authentication, SN=880, FN=0, Flags=........\
> 22487 116.715413 TpLinkTechno\_62:45:e7 → 9e:8c:fb:49:d4:52 802.11 41 Authentication, SN=3566, FN=0, Flags=....R...

The source and destination addresses show the client and access point involved in each exchange. Repeated frames can indicate retransmissions in the capture.

### Inspect a specific client <a href="#authentication-packet-analysis-inspect-a-specific-client" id="authentication-packet-analysis-inspect-a-specific-client"></a>

Filter frames that contain a client MAC address:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 11 && wlan.addr == AA:BB:CC:DD:EE:FF" 2>/dev/null
```
{% endcode %}

Replace `AA:BB:CC:DD:EE:FF` with the client MAC address from your authorized capture.

### Review packet fields <a href="#authentication-packet-analysis-review-packet-fields" id="authentication-packet-analysis-review-packet-fields"></a>

Use verbose output to inspect the authentication exchange:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 11" -V 2>/dev/null
```
{% endcode %}

Review these fields:

* **Source and destination addresses** identify both parties.
* **Authentication algorithm** identifies the 802.11 authentication method.
* **Transaction sequence number** shows the exchange step.
* **Status code** indicates whether the access point accepted the request.

### Interpret the results <a href="#authentication-packet-analysis-interpret-the-results" id="authentication-packet-analysis-interpret-the-results"></a>

An authentication frame confirms an attempted 802.11 authentication exchange. It does not confirm that the client associated or gained network access.

Correlate the frame with later association and EAPOL traffic. Use timestamps and MAC addresses to follow the same client through the connection sequence.

---

## Deauthentication Packet Analysis <a href="#deauthentication-packet-analysis" id="deauthentication-packet-analysis"></a>

### Overview <a href="#deauthentication-packet-analysis-overview" id="deauthentication-packet-analysis-overview"></a>

A deauthentication frame ends an existing 802.11 authentication relationship. An access point or client can send this management frame.

The frame includes a reason code. This code describes why the sender ended the relationship.

Analyze captures from networks you own or are authorized to assess.

### Filter deauthentication frames <a href="#deauthentication-packet-analysis-filter-deauthentication-frames" id="deauthentication-packet-analysis-filter-deauthentication-frames"></a>

Deauthentication frames use management-frame subtype `12`. Filter a saved capture with Tshark:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 12" 2>/dev/null
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{91A80830-0A9A-4750-8BE1-B6DF4943F33B}.png" alt=""><figcaption></figcaption></figure>

### List destination MAC addresses <a href="#deauthentication-packet-analysis-list-destination-mac-addresses" id="deauthentication-packet-analysis-list-destination-mac-addresses"></a>

Extract the unique destination addresses from the matching frames:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 12" -Tfields -e wlan.da 2>/dev/null | sort -u
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/{E907C363-8738-46AA-A95A-07C8AEA530D4}.png" alt=""><figcaption></figcaption></figure>

### Inspect a specific client <a href="#deauthentication-packet-analysis-inspect-a-specific-client" id="deauthentication-packet-analysis-inspect-a-specific-client"></a>

Filter frames that contain a client MAC address:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 12 && wlan.addr == AA:BB:CC:DD:EE:FF" 2>/dev/null
```
{% endcode %}

Replace `AA:BB:CC:DD:EE:FF` with the client MAC address from your authorized capture.

### Review packet fields <a href="#deauthentication-packet-analysis-review-packet-fields" id="deauthentication-packet-analysis-review-packet-fields"></a>

Use verbose output to inspect the frame details:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 12" -V 2>/dev/null
```
{% endcode %}

Review these fields:

* **Source address** identifies the frame sender.
* **Destination address** identifies the affected client or broadcast destination.
* **BSSID** identifies the related access point.
* **Reason code** identifies the stated cause of the deauthentication.

### Interpret the results <a href="#deauthentication-packet-analysis-interpret-the-results" id="deauthentication-packet-analysis-interpret-the-results"></a>

A deauthentication frame confirms that a sender ended an 802.11 authentication relationship. It does not, by itself, establish the underlying cause.

Review the reason code, source address, and nearby frames. Correlate the event with disassociation, authentication, and association traffic for the same client.

---

## Disassociation Packet Analysis <a href="#disassociation-packet-analysis" id="disassociation-packet-analysis"></a>

### Overview <a href="#disassociation-packet-analysis-overview" id="disassociation-packet-analysis-overview"></a>

A disassociation frame ends a client's association with an access point. The client can no longer exchange regular data through that association.

Unlike deauthentication, disassociation does not end the 802.11 authentication relationship. A client may authenticate and associate again afterward.

Analyze captures from networks you own or are authorized to assess.

### Filter disassociation frames <a href="#disassociation-packet-analysis-filter-disassociation-frames" id="disassociation-packet-analysis-filter-disassociation-frames"></a>

Disassociation frames use management-frame subtype `10`. Filter a saved capture with Tshark:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 10" 2>/dev/null
```
{% endcode %}

<figure><img src="../../../.gitbook/assets/image (450).png" alt=""><figcaption></figcaption></figure>

### List destination MAC addresses <a href="#disassociation-packet-analysis-list-destination-mac-addresses" id="disassociation-packet-analysis-list-destination-mac-addresses"></a>

Extract the destination address from each matching frame:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 10" -Tfields -e wlan.da 2>/dev/null | sort -u
```
{% endcode %}

### Inspect a specific client <a href="#disassociation-packet-analysis-inspect-a-specific-client" id="disassociation-packet-analysis-inspect-a-specific-client"></a>

Filter frames that contain a client MAC address:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 10 && wlan.addr == AA:BB:CC:DD:EE:FF" 2>/dev/null
```
{% endcode %}

Replace `AA:BB:CC:DD:EE:FF` with the client MAC address from your authorized capture.

### Review packet fields <a href="#disassociation-packet-analysis-review-packet-fields" id="disassociation-packet-analysis-review-packet-fields"></a>

Use verbose output to inspect the frame details:

{% code overflow="wrap" %}
```bash
tshark -r CAPTURE-01.cap -Y "wlan.fc.type_subtype == 10" -V 2>/dev/null
```
{% endcode %}

Review these fields:

* **Source address** identifies the frame sender.
* **Destination address** identifies the affected client or broadcast destination.
* **BSSID** identifies the related access point.
* **Reason code** identifies the stated cause of the disassociation.

### Interpret the results <a href="#disassociation-packet-analysis-interpret-the-results" id="disassociation-packet-analysis-interpret-the-results"></a>

A disassociation frame confirms that an association ended. It does not show whether the client subsequently reconnected.

Review the reason code, source address, and nearby frames. Correlate the event with later authentication and association traffic for the same client.
