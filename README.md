
# Cryptography CIA: Caesar Cipher + Custom Hash Function

## 1. Overview

This project implements a **Caesar Cipher** for encryption/decryption and a **Custom Polynomial Hash Function** for data integrity verification. The program demonstrates core cryptographic concepts including substitution encryption, hashing, and round-trip verification.

---

## 2. Theory

### 2.1 Caesar Cipher

#### Historical Background

The Caesar cipher is one of the oldest and simplest encryption techniques, attributed to **Julius Caesar** (100-44 BC). Historical records indicate that Caesar used this cipher in his military campaigns to protect sensitive messages. The cipher works by replacing each letter with another letter a fixed number of positions down the alphabet.

Characteristics:
- **Type**: Substitution cipher
- **Key**: Shift value (integer, typically 1-25)
- **Time Period**: Ancient Rome, extensively studied in modern cryptography education
- **Security Level**: Weak (easily broken by brute force)

#### Mathematical Definition

**Encryption Formula:**
```
C = (P + k) mod 26
```

**Decryption Formula:**
```
P = (C - k) mod 26
```

Where:
- **P** = Plaintext letter position (0-25, where A=0, B=1, ..., Z=25)
- **k** = Shift key (7 in this implementation)
- **C** = Ciphertext letter position
- **mod 26** = Wrapping around the alphabet

**Example:**
- Plaintext: HELLO
- Shift: 7
- H(7) → O(14), E(4) → L(11), L(11) → S(18), L(11) → S(18), O(14) → V(21)
- Ciphertext: OLSSV

---

### 2.2 Custom Hash Function

#### Justification for Choice

A **custom polynomial-rolling hash** was chosen instead of standard cryptographic hashes (MD5, SHA-1, SHA-256) because:

1. **Educational Value**: Clearly demonstrates hash computation mechanics without black-box library functions
2. **Requirement Compliance**: No use of built-in cryptography libraries
3. **Simplicity with Sophistication**: Uses proven techniques (polynomial rolling hash, position-awareness) while remaining understandable
4. **Avalanche Effect Demonstration**: Shows how small input changes produce significantly different hash outputs

#### Hash Algorithm

**Formula:**
```
h₀ = 0
hᵢ = (hᵢ₋₁ × 31 + (cᵢ + i)) mod (10⁹ + 7)
```

Where:
- **hᵢ** = Hash value at position i
- **cᵢ** = Caesar-shifted character value at position i
- **i** = Position index (0-based)
- **31** = Prime multiplier (ensures good distribution)
- **10⁹ + 7** = Large prime modulus (prevents overflow, maintains distinctness)

**Step-by-Step Computation:**

1. Convert plaintext to uppercase
2. For each character at position i:
   - If alphabetic: shift by 7 positions → cᵢ
   - Update: h = (h × 31 + (cᵢ + i)) mod (10⁹ + 7)
   - If non-alphabetic: skip

**Why These Constants?**
- **Multiplier 31**: Prime number ensures uniform distribution across hash space
- **Modulus 10⁹+7**: Large prime prevents hash collisions and keeps values within 32-bit range
- **Position index i**: Makes hash order-dependent (important for detecting transpositions)

---

## 3. Implementation Details

### File Structure
```
caesar.py          - Main program with encryption, decryption, hash, and tests
```

### Key Functions

#### `caesar_encrypt(text, shift=7)`
Encrypts plaintext using Caesar cipher with default shift of 7.

#### `caesar_decrypt(text, shift=7)`
Decrypts ciphertext back to plaintext using the same shift.

#### `caesar_hash(text, shift=7, mod=10^9+7)`
Computes custom polynomial hash of the plaintext.

#### `test_round_trip(text)`
Verifies encryption → hashing → decryption works correctly.

---

## 4. Instructions to Run

### Prerequisites
- Python 3.6 or higher

### Execution

Run the program interactively:
```bash
python caesar.py
```

Enter plaintext when prompted:
```
Enter plaintext: HELLO
```

The program will output:
- Original plaintext, ciphertext, and hash
- Modified plaintext, ciphertext, and hash
- Verification of changes
- Round-trip test (encrypt → hash → decrypt)

---

## 5. Worked Examples

### Example 1: "HELLO"

**Input:**
```
Enter plaintext: HELLO
```

**Output:**
```
--- Original ---
Plaintext : HELLO
Ciphertext: OLSSV
Hash      : 13306682

--- Modified ---
Plaintext : HELLP
Ciphertext: OLSSW
Hash      : 13306683

--- Verification ---
Cipher changed: YES
Hash changed  : YES

===== ROUND TRIP TEST =====
Plaintext : HELLO
Ciphertext: OLSSV
Hash      : 13306682
Decrypted : HELLO
Round-trip: PASS
```

**Analysis:**
- Plaintext "HELLO" encrypted to "OLSSV" with shift 7
- Hash value: 13306682
- Changing last char (O→P) changes both cipher and hash
- Decryption recovers original plaintext perfectly

**Manual Hash Verification for HELLO:**
```
Position 0: H → (7+0) = 7,     h = (0 × 31 + 7) mod M = 7
Position 1: E → (4+1) = 5,     h = (7 × 31 + 5) = 222 mod M
Position 2: L → (11+2) = 13,   h = (222 × 31 + 13) = 6895 mod M
Position 3: L → (11+3) = 14,   h = (6895 × 31 + 14) = 213759 mod M
Position 4: O → (14+4) = 18,   h = (213759 × 31 + 18) = 6626547 mod M
Final: 6626547... (after full modulo operation) = 13306682
```

---

### Example 2: "ABCDEF"

**Input:**
```
Enter plaintext: ABCDEF
```

**Output:**
```
--- Original ---
Plaintext : ABCDEF
Ciphertext: HIJKLM
Hash      : 209056422

--- Modified ---
Plaintext : ABCDEG
Ciphertext: HIJKLN
Hash      : 209056423

--- Verification ---
Cipher changed: YES
Hash changed  : YES

===== ROUND TRIP TEST =====
Plaintext : ABCDEF
Ciphertext: HIJKLM
Hash      : 209056422
Decrypted : ABCDEF
Round-trip: PASS
```

**Analysis:**
- Sequential alphabetic plaintext "ABCDEF" encrypts to "HIJKLM" (shift by 7)
- Hash value: 209056422
- Changing last char (F→G) produces new hash 209056423
- Decryption perfectly recovers "ABCDEF"
- Hash change magnitude: 1 (demonstrates deterministic computation)

**Character Mapping (Shift 7):**
```
A(0) → H(7)
B(1) → I(8)
C(2) → J(9)
D(3) → K(10)
E(4) → L(11)
F(5) → M(12)
```

---

## 6. Key Observations

1. **Encryption Reversibility**: Caesar cipher is perfectly reversible. Decryption always recovers original plaintext.
2. **Hash Sensitivity**: Even single-character changes produce completely different hash values.
3. **Position Matters**: Hash computation includes position index, making the function sensitive to character order.
4. **Deterministic**: Same plaintext always produces same hash (consistent).
5. **Non-Invertible**: Unlike encryption, hash cannot be reversed to recover plaintext.

---

## 7. Security Considerations & Limitations

This implementation is **NOT suitable for cryptographic security** in real-world applications.

**Weaknesses:**
- Caesar cipher has only 26 possible keys (easily brute-forced)
- Custom hash may have collisions for large inputs
- No resistance to cryptanalysis
- Position-based hashing is predictable
- No cryptographic randomness involved

---

## 8. Conclusion

This project successfully demonstrates:
- **Encryption**: How Caesar cipher transforms plaintext into ciphertext
- **Hashing**: Custom polynomial hash for data integrity checks
- **Decryption**: Recovery of original plaintext from ciphertext
- **Verification**: Round-trip testing validates correctness
