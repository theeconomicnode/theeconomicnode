# SHRINCS source pin for #159 (read in full December 22, 2026)
Source: the SHRINCS draft, "BIP: 363, SHRINCS: A Compact Hash-Based Signature Scheme", Status Draft, Version 0.2.0 (changelog: 0.2.0 dated 2026-12-10 "Initial submission to the BIPs repository"; 0.1.0 dated 2026-08-26 "Publication of the draft on the Bitcoin Development Mailing List"), header "Assigned: 2026-12-15". Fetched from https://raw.githubusercontent.com/SHRINCS/shrincs-bip/main/SHRINCS.md on 2026-12-22; the file as read has sha256 1c1b33f193e28b6d4902ce409373f89c37d922a01b535cd0f147218acf38e73d. A git commit id could not be read (GitHub API access not available here), so the pin is version plus file hash.
Announcement (first draft, Aug 26, 2026): https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8 (public key 48 bytes; stateful signatures 548 bytes at the smallest; stateless fallback 5,777 bytes; says signatures grow as a key is reused; "Do NOT use in production").
What the draft v0.2.0 states, quoted from its size table: public key 48 bytes; stateful signature 548 to 4,615 bytes; stateless signature 5,777 bytes. Growth rule (section on the tree shape): "subsequent signatures will grow larger at a rate of 16 or 17 bytes per signature issued", with the last signature the same length as the penultimate one; the stateful path is exhausted after depth + 1 signatures.
Differences from what the study used: sizes 548 / 5,777 / 48 are the same. The stateful maximum is 4,615 here (the study's earlier sources said 4,619; the study does not use the maximum). Growth is "16 or 17 bytes", the study assumed 16 (4 vB per earlier signature; 17 bytes would be 4.25 vB, 21.25 sats at 5 sat/vB).
What the draft does not state: any on-chain spend layout (witness items, script, control block) or a witness discount ("This specification does not define such a discount"). So the study's byte layout (Amendment 1) remains the study's own assumption, not a draft-defined path.

## What is published here, and why not the draft itself
The draft file carries its authors' personal contact addresses, which we do not republish. The pin is therefore the version (0.2.0), the file's SHA-256 above, and the lines the study relies on, quoted from the file as read:
- "Public key | 48 bytes"
- "Stateful signature | 548 - 4615 bytes"
- "Stateless signature | 5777 bytes"
- Growth: "subsequent signatures will grow larger at a rate of 16 or 17 bytes per signature issued"
- "This specification does not define such a discount." (on a witness discount)
To check: fetch the file from https://raw.githubusercontent.com/SHRINCS/shrincs-bip/main/SHRINCS.md (a moving branch: a later version will have a different hash) and compare its SHA-256 with the one above; a later version is a different draft, not a correction of this pin.
