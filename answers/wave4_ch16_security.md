# Wave 4 - Chapter 16: Security (10 questions, newest paper first)

Book: Silberschatz 10th ed. Ch16 - §16.1 The Security Problem, §16.2 Program Threats, §16.3 System and Network Threats, §16.4 Cryptography as a Security Tool (§16.4.1.1 symmetric encryption, §16.4.1.2 asymmetric encryption / RSA, §16.4.1.3 authentication, §16.4.1.4 key distribution, §16.4.3 TLS).
Slide decks: 15-security (slides 24, 28) and 18-cryptosystem (slides 5, 8, 9); figures used: slide crops `18-cryptosystem_p05.png`, `18-cryptosystem_p09.png` and the Excalidraw drawing `c16_sym_vs_asym.png` (source `excalidraw/src/c16_sym_vs_asym.excalidraw`).
The RSA example (p = 7, q = 13, m = 69) and the hardness figures were verified by code: `scripts/wave4_ch16_verify.py`, output `wave4_ch16_verify_output.txt`. The RSA key-generation numbers are in the book (Fig 16.8); the step-by-step modular arithmetic and the hardness timings are standard knowledge verified by the script, not book text.
Order: 2025 -> 2024 -> 2023 -> 2021 -> 2019 (newest first, then paper order). IDs: 2025-Q7c, 2025-Q7e, 2024-Q7C, 2023-Q1E, 2023-Q9c, 2021-Q7b-ii, 2021-Q8b-ii, 2019-Q9b-i, 2019-Q9b-ii, 2019-Q10b-i. (2019-Q9b-iii, the capability list, belongs to the Protection chapter and is not answered here.)

---

## 2025

### 2025-Q7c  [5 marks]
> **Question (as printed):** "Differentiate between Public/Asymmetric key cryptography and Symmetric key cryptography."

**Symmetric vs asymmetric key cryptosystem (Silberschatz 10e, §16.4.1.1 to §16.4.1.4).**

Both are encryption algorithms with sets of keys K, messages M and ciphertexts C and functions E and D such that only a holder of the right key can recover m from c. They differ in how many keys are used and who holds them.

| Basis | Symmetric key cryptosystem | Asymmetric (public-key) cryptosystem |
|---|---|---|
| Keys | **One** key k, used for both encryption and decryption (c = E_k(m), m = D_k(c)) | **Two** keys: public k_e (encrypt) and private k_d (decrypt); RSA: c = m^k_e mod N, m = c^k_d mod N |
| Secrecy of key | The single key must be kept secret by both parties | Only the private key is secret; the public key may be given to everybody |
| Key distribution | Hard: the secret key must reach the other party securely (out of band or via a trusted third party) | Easy: the public key is published; only its authenticity must be assured (digital certificates) |
| Keys for n users | Every communicating pair needs its own key: n(n − 1)/2 keys in total (a user talking to N others needs N keys) | One key pair per user: n private keys; a public key per recipient is just stored in a key ring |
| Speed / cost | Fast, cheap; suited to bulk data and long messages | Much slower and computationally expensive; suited to small data, authentication and key distribution |
| Typical algorithms | DES, triple DES, AES; stream ciphers | RSA; elliptic-curve algorithms (shorter keys for the same strength) |
| Security rests on | Secrecy of k and key length (DES 56-bit keys can be exhaustively searched; AES 128/192/256) | Infeasibility of deriving k_d from k_e, N (factoring N = p·q) |
| Authentication | A MAC with the shared secret: anyone holding k can both create and verify the authenticator | Digital signature: signed with the private key, verified by anyone with the public key, so it gives non-repudiation |

**Conclusion.** The two are used together. Because asymmetric cryptography is far more expensive, it is not used for general-purpose bulk encryption; the book's TLS example uses asymmetric cryptography to set up a session key and then symmetric encryption for the rest of the session (§16.4.3).

*Draw/refer: 15-security slide 24 (symmetric, one key k with "key exchange") next to slide 28 (RSA: public key 5,91 encrypts, private key 29,91 decrypts); or the two-row key-flow figure drawn for 2025-Q7e.*

---
### 2025-Q7e  [5 marks]
> **Question (as printed):** "What is the limitation of Symmetric key cryptography? Is it possible to derive private key from the corresponding public key?"

**Limitation of symmetric key cryptography (Silberschatz 10e, §16.4.1.1, §16.4.1.4).** The same secret key k is needed at both ends, so the whole security depends on getting k to the other party and keeping it secret:
- **Key distribution problem.** The delivery of the symmetric key is "a huge challenge". It is done out-of-band (paper, conversation) or through a trusted third party, and such methods do not scale. If the key is intercepted on the way, every message is exposed.
- **Key management / scalability.** A user who wants to talk privately to N other users needs N keys, and for more security must change them frequently; for n users n(n − 1)/2 pairwise keys are needed (code check: 45 keys for 10 users, 4,950 for 100, 499,500 for 1,000).
- **No signature / non-repudiation.** Because both sides hold the same key, the receiver can also create valid messages, so it cannot prove to a third party who sent a message.
- **Trust in both ends.** Anybody holding k can read and forge all traffic protected by it, and a long-used key becomes vulnerable (block ciphers with a key used for a long time, DES with its 56-bit key being searchable).

Asymmetric key cryptography was invented to remove the first two limitations: the key is not shipped secretly; users need only one private key each. The comparison is:

| Basis | Symmetric key cryptosystem | Asymmetric (public-key) cryptosystem |
|---|---|---|
| Keys | **One** key k, used for both encryption and decryption (c = E_k(m), m = D_k(c)) | **Two** keys: public k_e (encrypt) and private k_d (decrypt); RSA: c = m^k_e mod N, m = c^k_d mod N |
| Secrecy of key | The single key must be kept secret by both parties | Only the private key is secret; the public key may be given to everybody |
| Key distribution | Hard: the secret key must reach the other party securely (out of band or via a trusted third party) | Easy: the public key is published; only its authenticity must be assured (digital certificates) |
| Keys for n users | Every communicating pair needs its own key: n(n − 1)/2 keys in total (a user talking to N others needs N keys) | One key pair per user: n private keys; a public key per recipient is just stored in a key ring |
| Speed / cost | Fast, cheap; suited to bulk data and long messages | Much slower and computationally expensive; suited to small data, authentication and key distribution |
| Typical algorithms | DES, triple DES, AES; stream ciphers | RSA; elliptic-curve algorithms (shorter keys for the same strength) |
| Security rests on | Secrecy of k and key length (DES 56-bit keys can be exhaustively searched; AES 128/192/256) | Infeasibility of deriving k_d from k_e, N (factoring N = p·q) |
| Authentication | A MAC with the shared secret: anyone holding k can both create and verify the authenticator | Digital signature: signed with the private key, verified by anyone with the public key, so it gives non-repudiation |

![18-cryptosystem p5 - symmetric encryption: one key k, with a key-exchange step between sender and receiver](../images/18-cryptosystem_p05.png)

![symmetric (one shared key) versus asymmetric (public/private key pair) key flow](../images/c16_sym_vs_asym.png)

**Second part: is it possible to derive the private key from the public key?**

**Answer: No. Deriving the private key from the public key is computationally infeasible (§16.4.1.2).**

- In RSA the public key is (k_e, N) with N = p·q, the product of two large random primes (for example 2048 bits each). The private key is (k_d, N), where k_d is the inverse of k_e modulo (p − 1)(q − 1), i.e. k_e·k_d mod (p − 1)(q − 1) = 1.
- Everything the attacker has (k_e, N and the ciphertext) is public, but **computing k_d needs (p − 1)(q − 1), and that needs p and q**, i.e. the factorisation of N. Conversely, anyone who knows N and (p − 1)(q − 1) can recover p and q (p + q = N − (p − 1)(q − 1) + 1), so finding k_d is as hard as factoring N.
- **Multiplying** two primes is easy, but **factoring** their product has no known efficient algorithm: trial division needs about √N steps. For p and q of 1024 bits that is about 2^1023 divisions, which is impossible in practice (code check: for small p, q the work grows about 4 times for every 2 extra bits of p and q).
- This one-way property is exactly what the scheme relies on, so k_e can be published without any risk to k_d. (Only for toy values such as N = 91 = 7 × 13 can the attacker factor N at once and compute k_d = 29.)

---

## 2024

### 2024-Q7C  [5 marks]
> **Question (as printed):** "Differentiate between Symmetric Key Cryptosystem and Asymmetric Key Cryptosystem."

**Symmetric vs asymmetric key cryptosystem (Silberschatz 10e, §16.4.1.1 to §16.4.1.4).**

Both are encryption algorithms with sets of keys K, messages M and ciphertexts C and functions E and D such that only a holder of the right key can recover m from c. They differ in how many keys are used and who holds them.

| Basis | Symmetric key cryptosystem | Asymmetric (public-key) cryptosystem |
|---|---|---|
| Keys | **One** key k, used for both encryption and decryption (c = E_k(m), m = D_k(c)) | **Two** keys: public k_e (encrypt) and private k_d (decrypt); RSA: c = m^k_e mod N, m = c^k_d mod N |
| Secrecy of key | The single key must be kept secret by both parties | Only the private key is secret; the public key may be given to everybody |
| Key distribution | Hard: the secret key must reach the other party securely (out of band or via a trusted third party) | Easy: the public key is published; only its authenticity must be assured (digital certificates) |
| Keys for n users | Every communicating pair needs its own key: n(n − 1)/2 keys in total (a user talking to N others needs N keys) | One key pair per user: n private keys; a public key per recipient is just stored in a key ring |
| Speed / cost | Fast, cheap; suited to bulk data and long messages | Much slower and computationally expensive; suited to small data, authentication and key distribution |
| Typical algorithms | DES, triple DES, AES; stream ciphers | RSA; elliptic-curve algorithms (shorter keys for the same strength) |
| Security rests on | Secrecy of k and key length (DES 56-bit keys can be exhaustively searched; AES 128/192/256) | Infeasibility of deriving k_d from k_e, N (factoring N = p·q) |
| Authentication | A MAC with the shared secret: anyone holding k can both create and verify the authenticator | Digital signature: signed with the private key, verified by anyone with the public key, so it gives non-repudiation |

**Conclusion.** The two are used together. Because asymmetric cryptography is far more expensive, it is not used for general-purpose bulk encryption; the book's TLS example uses asymmetric cryptography to set up a session key and then symmetric encryption for the rest of the session (§16.4.3).

*Draw/refer: 15-security slide 24 (symmetric, one key k with "key exchange") next to slide 28 (RSA: public key 5,91 encrypts, private key 29,91 decrypts); or the two-row key-flow figure drawn for 2025-Q7e.*

---

## 2023

### 2023-Q1E  [3 marks]
> **Question (as printed):** "Why is it not feasible to obtain a private key given the corresponding public key and the product of the corresponding two prime numbers?"

**Answer: No. Deriving the private key from the public key is computationally infeasible (§16.4.1.2).**

- In RSA the public key is (k_e, N) with N = p·q, the product of two large random primes (for example 2048 bits each). The private key is (k_d, N), where k_d is the inverse of k_e modulo (p − 1)(q − 1), i.e. k_e·k_d mod (p − 1)(q − 1) = 1.
- Everything the attacker has (k_e, N and the ciphertext) is public, but **computing k_d needs (p − 1)(q − 1), and that needs p and q**, i.e. the factorisation of N. Conversely, anyone who knows N and (p − 1)(q − 1) can recover p and q (p + q = N − (p − 1)(q − 1) + 1), so finding k_d is as hard as factoring N.
- **Multiplying** two primes is easy, but **factoring** their product has no known efficient algorithm: trial division needs about √N steps. For p and q of 1024 bits that is about 2^1023 divisions, which is impossible in practice (code check: for small p, q the work grows about 4 times for every 2 extra bits of p and q).
- This one-way property is exactly what the scheme relies on, so k_e can be published without any risk to k_d. (Only for toy values such as N = 91 = 7 × 13 can the attacker factor N at once and compute k_d = 29.)

---
### 2023-Q9c  [marks not printed; answered as a full 5-mark question]
> **Question (as printed):** "Compare and contrast Symmetric Key and Asymmetric Key cryptosystem."

**Symmetric vs asymmetric key cryptosystem (Silberschatz 10e, §16.4.1.1 to §16.4.1.4).**

Both are encryption algorithms with sets of keys K, messages M and ciphertexts C and functions E and D such that only a holder of the right key can recover m from c. They differ in how many keys are used and who holds them.

| Basis | Symmetric key cryptosystem | Asymmetric (public-key) cryptosystem |
|---|---|---|
| Keys | **One** key k, used for both encryption and decryption (c = E_k(m), m = D_k(c)) | **Two** keys: public k_e (encrypt) and private k_d (decrypt); RSA: c = m^k_e mod N, m = c^k_d mod N |
| Secrecy of key | The single key must be kept secret by both parties | Only the private key is secret; the public key may be given to everybody |
| Key distribution | Hard: the secret key must reach the other party securely (out of band or via a trusted third party) | Easy: the public key is published; only its authenticity must be assured (digital certificates) |
| Keys for n users | Every communicating pair needs its own key: n(n − 1)/2 keys in total (a user talking to N others needs N keys) | One key pair per user: n private keys; a public key per recipient is just stored in a key ring |
| Speed / cost | Fast, cheap; suited to bulk data and long messages | Much slower and computationally expensive; suited to small data, authentication and key distribution |
| Typical algorithms | DES, triple DES, AES; stream ciphers | RSA; elliptic-curve algorithms (shorter keys for the same strength) |
| Security rests on | Secrecy of k and key length (DES 56-bit keys can be exhaustively searched; AES 128/192/256) | Infeasibility of deriving k_d from k_e, N (factoring N = p·q) |
| Authentication | A MAC with the shared secret: anyone holding k can both create and verify the authenticator | Digital signature: signed with the private key, verified by anyone with the public key, so it gives non-repudiation |

**Conclusion.** The two are used together. Because asymmetric cryptography is far more expensive, it is not used for general-purpose bulk encryption; the book's TLS example uses asymmetric cryptography to set up a session key and then symmetric encryption for the rest of the session (§16.4.3).

*Draw/refer: 15-security slide 24 (symmetric, one key k with "key exchange") next to slide 28 (RSA: public key 5,91 encrypts, private key 29,91 decrypts); or the two-row key-flow figure drawn for 2025-Q7e.*

---

## 2021

### 2021-Q7b-ii  [3 marks]
> **Question (as printed):** "What is Symmetric key encryption?"

**Symmetric key encryption (Silberschatz 10e, §16.4.1.1).**

- **Definition.** In a symmetric encryption algorithm the **same key k is used to encrypt and to decrypt**. Hence k must be kept secret and be known only to the sender and the receiver.
- **Components.** A set K of keys, a set M of messages, a set C of ciphertexts, an encrypting function E_k : M → C and a decrypting function D_k : C → M, both efficiently computable, with D_k(E_k(m)) = m. A computer that does not hold k cannot get m from c, so it must be infeasible to derive k from the ciphertexts.
- **Working.** (1) Sender and receiver first agree on the secret key k (key exchange, directly or through a trusted third party). (2) Sender computes the ciphertext **c = E_k(m)** and sends it over the insecure channel. (3) An eavesdropper sees only c. (4) Receiver recovers **m = D_k(c)** with the same k.
- **Algorithms (book).** DES: block cipher, 64-bit block, 56-bit key, substitution and permutation steps; now considered insecure because the key can be searched exhaustively. Triple DES: c = E_k3(D_k2(E_k1(m))), effective key length 168 bits with three keys. AES (adopted by NIST in 2001): 128-bit blocks, keys of 128, 192 or 256 bits. Stream ciphers encrypt a bit/byte stream by XOR-ing it with a pseudo-random keystream generated from the key.
- **Merits / demerit.** Fast and cheap to compute, so it is used for bulk data. Demerit: the secret key has to be delivered securely to the other party (key distribution), and a user who talks privately to N others needs N keys (§16.4.1.4).

*Draw/refer: 18-cryptosystem slide 5 (= 15-security slide 24; Figure 16.7): sender -> E(k) -> ciphertext on the insecure channel (attacker watching) -> D(k) -> receiver, with a "key exchange" circle feeding the same key k to both sides.*

---
### 2021-Q8b-ii  [7 marks]
> **Question (as printed):** "How is Asymmetric key Encryption performed? You may take the help of an example."

**Public-key (asymmetric key) encryption (Silberschatz 10e, §16.4.1.2).**

- **Definition.** In an asymmetric encryption algorithm there are **two different keys: an encryption key and a decryption key**. The entity that wants to receive secret messages creates the pair and makes one of them, the **public key**, available to anyone. Anyone can use it to encrypt a message to that entity, but only the holder of the matching **private key** can decrypt it. The private key is never sent anywhere.
- **RSA (the book's example algorithm, the most widely used asymmetric algorithm).** Choose two large random primes p and q and let N = p·q. Public key = (k_e, N), private key = (k_d, N), where k_e·k_d mod (p − 1)(q − 1) = 1. **Encryption: c = E(m) = m^k_e mod N. Decryption: m = D(c) = c^k_d mod N.** It must be computationally infeasible to derive (k_d, N) from (k_e, N), which is why k_e can be published openly.
- **Working.** (1) Receiver generates (public, private) key pair and publishes the public key. (2) Sender encrypts m with the receiver's public key and sends c over the insecure channel. (3) Only the receiver's private key can decrypt c; an eavesdropper who has the public key and c still cannot. For two-way communication each side publishes its own public key.
- **Merits.** No secret key has to be delivered; a user needs only one private key however many people he talks to (public keys are kept in a simple key ring). Also gives digital signatures (use the keys in the reverse order) and key distribution.
- **Demerits.** Much more computationally expensive than symmetric encryption, so it is used for small amounts of data, authentication, confidentiality and key distribution, not bulk encryption. The authenticity of a public key must be assured (man-in-the-middle attack with a "bad" public key); digital certificates signed by a certificate authority solve this.

*Draw/refer: 18-cryptosystem slide 9 (= 15-security slide 28; Figure 16.8): encrypt with the public key, decrypt with the private key.*

**Worked example: RSA with small numbers (§16.4.1.2, Figure 16.8; every number below was checked by code in `scripts/wave4_ch16_verify.py`, output in `wave4_ch16_verify_output.txt`).** Only textbook-sized numbers are used so that it can be done by hand; real keys use primes of 1024 to 2048 bits.

| Step | Computation | Result |
|---|---|---|
| 1. Choose two primes | p = 7, q = 13 | |
| 2. Modulus N | N = p × q = 7 × 13 | **N = 91** |
| 3. Euler value | (p − 1)(q − 1) = 6 × 12 | **72** |
| 4. Public exponent k_e: relatively prime to 72 and < 72 | gcd(5, 72) = 1 (2, 3, 4 share a factor with 72) | **k_e = 5** |
| 5. Private exponent k_d with k_e·k_d mod 72 = 1 | 5 × 29 = 145 = 2 × 72 + 1 | **k_d = 29** |
| 6. Keys | | **public key (5, 91); private key (29, 91)** |
| 7. Encrypt m = 69 with the public key | c = 69^5 mod 91: 69² mod 91 = 29, 69⁴ mod 91 = 22, 69⁵ = 22 × 69 mod 91 | **c = 62** |
| 8. Decrypt with the private key | m = 62^29 mod 91, 29 = 16 + 8 + 4 + 1: 62² = 22, 62⁴ = 29, 62⁸ = 22, 62¹⁶ = 29 (mod 91); 29 × 22 × 29 × 62 mod 91 | **m = 69** |

The receiver publishes (5, 91); the sender sends 62 over the insecure channel; only the holder of 29 recovers 69. Code check: all 91 messages 0 to 90 encrypt and decrypt correctly with these keys, and using the keys the other way round (sign with 29, verify with 5) also works, which is the basis of digital signatures.

![18-cryptosystem p9 - RSA example: message 69, encrypt with key (5, 91) giving 62, decrypt with key (29, 91) giving 69](../images/18-cryptosystem_p09.png)

**Why the private key stays secret (product of two primes).** An attacker knows (5, 91) and 62. To get k_d = 29 he needs (p − 1)(q − 1) = 72, and for that he must factor 91 = 7 × 13. Here that takes 4 trial divisions, so this toy key is breakable; but for N of 2048 bits (two 1024-bit primes) trial division needs about 2^1023 divisions and no efficient factoring method is known. Code check: the work for factoring N = p·q by trial division grows about 4 times for every 2 extra bits of p and q (4,144 divisions for 14-bit primes, 4,334,757 for 24-bit primes). Multiplying p and q, by contrast, is instant (two 1024-bit primes were generated and multiplied in about a second). The easy direction is public, the hard direction is the secret.

*Draw/refer: 18-cryptosystem slide 9 (= 15-security slide 28) for the figure, and slide 8 for the numbers.*

---

## 2019

### 2019-Q9b-i  [3 marks]
> **Question (as printed):** "What are the different threats?"

**Threats to a computer system (Silberschatz 10e, §16.1 to §16.3).** A system is secure if its resources are used and accessed as intended under all circumstances. A *threat* is the potential for a security violation; an *attack* is an attempt to break security. The threats fall into these groups:

| Group | Threat | What it is |
|---|---|---|
| **Security violations (§16.1)** | Breach of confidentiality | Unauthorised reading of data (theft of information) |
| | Breach of integrity | Unauthorised modification of data |
| | Breach of availability | Unauthorised destruction of data (e.g. web-site defacement) |
| | Theft of service | Unauthorised use of resources (e.g. an installed daemon acting as a file server) |
| | Denial of service | Preventing legitimate use of the system |
| **Attack methods (§16.1)** | Masquerading, replay attack, message modification, man-in-the-middle attack (session hijacking), privilege escalation | Pretending to be another party, repeating a valid transmission, altering data in transit, sitting between sender and receiver, gaining more privileges than allowed |
| **Program threats (§16.2)** | Trojan horse (incl. spyware, ransomware, login "Trojan mule") | A program that acts in a clandestine or malicious way instead of only its stated function |
| | Trap door (back door) and logic bomb | A hole left by the programmer that only he can use; a trap door that triggers only under a specific logic condition |
| | Virus | A fragment of code embedded in a legitimate program that replicates itself and infects other programs; needs human activity to spread |
| | Code injection / buffer overflow | Unbounded copy (e.g. strcpy) overwrites the stack, including the return address, so attacker code runs |
| **System and network threats (§16.3)** | Worm | A program that uses a network to replicate itself without human help (e.g. the Morris Internet worm) |
| | Port scanning | Automated probing of ports to find which services and vulnerabilities exist (a means of attack, not itself an attack) |
| | Denial of service (DoS / DDoS) | Overloading a facility (or many zombie machines overloading it) so that legitimate users cannot use it; sniffing and spoofing of network traffic |

**Defence.** Security must be applied at four levels: physical, network, operating system and application (Figure 16.1); the weakest level decides the strength of the whole. Absolute protection is impossible, but cryptography, authentication, least privilege and firewalls make the cost to an intruder high enough to deter most of them.

---
### 2019-Q9b-ii  [3 marks]
> **Question (as printed):** "What is Public key encryption?"

**Public-key (asymmetric key) encryption (Silberschatz 10e, §16.4.1.2).**

- **Definition.** In an asymmetric encryption algorithm there are **two different keys: an encryption key and a decryption key**. The entity that wants to receive secret messages creates the pair and makes one of them, the **public key**, available to anyone. Anyone can use it to encrypt a message to that entity, but only the holder of the matching **private key** can decrypt it. The private key is never sent anywhere.
- **RSA (the book's example algorithm, the most widely used asymmetric algorithm).** Choose two large random primes p and q and let N = p·q. Public key = (k_e, N), private key = (k_d, N), where k_e·k_d mod (p − 1)(q − 1) = 1. **Encryption: c = E(m) = m^k_e mod N. Decryption: m = D(c) = c^k_d mod N.** It must be computationally infeasible to derive (k_d, N) from (k_e, N), which is why k_e can be published openly.
- **Working.** (1) Receiver generates (public, private) key pair and publishes the public key. (2) Sender encrypts m with the receiver's public key and sends c over the insecure channel. (3) Only the receiver's private key can decrypt c; an eavesdropper who has the public key and c still cannot. For two-way communication each side publishes its own public key.
- **Merits.** No secret key has to be delivered; a user needs only one private key however many people he talks to (public keys are kept in a simple key ring). Also gives digital signatures (use the keys in the reverse order) and key distribution.
- **Demerits.** Much more computationally expensive than symmetric encryption, so it is used for small amounts of data, authentication, confidentiality and key distribution, not bulk encryption. The authenticity of a public key must be assured (man-in-the-middle attack with a "bad" public key); digital certificates signed by a certificate authority solve this.

*Draw/refer: 18-cryptosystem slide 9 (= 15-security slide 28; Figure 16.8): encrypt with the public key, decrypt with the private key.*

---
### 2019-Q10b-i  [3 marks]
> **Question (as printed):** "What is Symmetric key encryption?"

**Symmetric key encryption (Silberschatz 10e, §16.4.1.1).**

- **Definition.** In a symmetric encryption algorithm the **same key k is used to encrypt and to decrypt**. Hence k must be kept secret and be known only to the sender and the receiver.
- **Components.** A set K of keys, a set M of messages, a set C of ciphertexts, an encrypting function E_k : M → C and a decrypting function D_k : C → M, both efficiently computable, with D_k(E_k(m)) = m. A computer that does not hold k cannot get m from c, so it must be infeasible to derive k from the ciphertexts.
- **Working.** (1) Sender and receiver first agree on the secret key k (key exchange, directly or through a trusted third party). (2) Sender computes the ciphertext **c = E_k(m)** and sends it over the insecure channel. (3) An eavesdropper sees only c. (4) Receiver recovers **m = D_k(c)** with the same k.
- **Algorithms (book).** DES: block cipher, 64-bit block, 56-bit key, substitution and permutation steps; now considered insecure because the key can be searched exhaustively. Triple DES: c = E_k3(D_k2(E_k1(m))), effective key length 168 bits with three keys. AES (adopted by NIST in 2001): 128-bit blocks, keys of 128, 192 or 256 bits. Stream ciphers encrypt a bit/byte stream by XOR-ing it with a pseudo-random keystream generated from the key.
- **Merits / demerit.** Fast and cheap to compute, so it is used for bulk data. Demerit: the secret key has to be delivered securely to the other party (key distribution), and a user who talks privately to N others needs N keys (§16.4.1.4).

*Draw/refer: 18-cryptosystem slide 5 (= 15-security slide 24; Figure 16.7): sender -> E(k) -> ciphertext on the insecure channel (attacker watching) -> D(k) -> receiver, with a "key exchange" circle feeding the same key k to both sides.*
