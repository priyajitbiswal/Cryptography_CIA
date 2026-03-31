
---

# Cryptography CIA - Caesar Cipher Based Hashing Program

---

## Overview

This program demonstrates two core concepts:

1. Caesar Cipher (Encryption)
2. Custom Hash Function (based on Caesar + Rolling Hash)

The program:

* Takes a plaintext input
* Generates a Caesar cipher (shift = 7)
* Computes a hash value
* Modifies the plaintext slightly
* Shows how both cipher and hash change

---

## 1. Caesar Cipher

### Definition

The Caesar cipher is a substitution cipher where each letter is shifted by a fixed number.

### Formula

```
C = (P + k) mod 26
```

Where:

* P = plaintext letter (0–25)
* k = shift (7 in this program)
* C = ciphertext letter

---

### Example

Plaintext:

```
HELLO
```

Shift = 7

```
H → O  
E → L  
L → S  
L → S  
O → V  
```

Ciphertext:

```
OLSSV
```

---

## 2. Hash Function (Custom Design)

### Idea

The hash function combines:

* Caesar transformation
* Position-based variation
* Polynomial rolling hash

---

### Formula

Step 1: Caesar transformation

```
c_i = (P_i + k) mod 26
```

Step 2: Hash computation

```
H = (H * 31 + (c_i + i)) mod M
```

Where:

* H = hash value
* c_i = shifted character value
* i = position index
* M = large modulus (10^9 + 7)

---

### Key Components

* c_i: Caesar-shifted value
* i: position index (adds variation)
* 31: multiplier for spreading values
* mod M: keeps result within bounds

---

## 3. Algorithm

### Step 1: Input

* Read plaintext string

### Step 2: Caesar Encryption

* For each character:

  * Convert to uppercase
  * Apply shift (mod 26)
  * Build ciphertext

### Step 3: Hash Computation

* Initialize hash = 0
* For each character:

  * Convert to number
  * Apply shift
  * Update:

    ```
    hash = hash * 31 + (c + index)
    ```
  * Apply modulo

### Step 4: Modify Plaintext

* Change last character slightly

### Step 5: Recompute

* Generate new ciphertext and hash

### Step 6: Compare

* Check if ciphertext changed
* Check if hash changed

---

## 4. Example Run

Input:

```
Enter plaintext: HELLO
```

Output:

```
--- Original ---
Plaintext : HELLO
Ciphertext: OLSSV
Hash value: 13306682

--- Modified ---
Plaintext : HELLP
Ciphertext: OLSSW
Hash value: 13306683

--- Verification ---
Ciphertext changed: YES
Hash value changed: YES
```

---

## 5. Observations

* Caesar cipher is reversible and predictable
* Hash function compresses input into a single value
* Small input changes produce different hash outputs
* Position (i) improves variation
* Multiplication by 31 ensures order sensitivity

---

## Limitations

This is not a cryptographically secure hash function.

Reasons:

* Linear structure
* Possible collisions
* Weak resistance to attacks
* No strong avalanche effect

---

## Conclusion

This program demonstrates:

* Difference between encryption and hashing
* Importance of position and order in hashing
* Basic idea of rolling hash functions

It is useful for understanding concepts but not suitable for real security applications.
