# Custom Password Manager

**This is basically a custom encrypted password vault for myself.** 

I built this password manager from scratch using Python. The goal wasn't just to create something that generates and stores passwords (or else I would've just asked Claude to), but to really test my understanding of cryptography, what it means to protect sensitive information, my long-deserted Python skills and, sadly, the always-needed account verification because I forgot my password.

**What I built**

The application is a terminal-based password manager. It allows me to:

- Add passwords I've already created.
- Generate passwords, regenerate them until I'm happy, and save them.
- Store multiple accounts for the same service.
- View all saved accounts or search for a specific service.
- Reveal individual passwords when needed.
- Protect the vault with a master password.

**How it works**

You have a vault. You secure access to this vault with your **master password**.

I used **Argon2id** to derive a 256-bit encryption key from the master password. Why? Well, the encryption algorithm I'm using requires a 32-byte (256-bit) encryption key. Creating and remembering a 256-bit password, let alone an actual encryption key that meets cryptographic requirements, is basically impossible — so we really needed Argon2id.

Now, this key isn't just created from the master password alone. It has friends, like a **salt**. A salt is a randomly generated value used alongside the master password during key derivation. It ensures that even if two people use the same master password, they won't end up with the same encryption key (assuming they have different salts).

Why does that matter? Without salts, the same password would produce the same derived key, making certain attacks easier. So, a randomly generated salt and stored Argon2id parameters ensure that I can derive the same key when I unlock the vault later.

For encryption, I used **XChaCha20-Poly1305**. Now, remember that 32-byte encryption key we derived earlier? This is where it comes in.

XChaCha20-Poly1305 is an authenticated encryption algorithm. In simple terms, it does two important things: it encrypts our data so that people without the correct key cannot read it, and it helps us detect if that encrypted data has been modified.

Before storing anything, each credential record is converted into JSON and then encoded into bytes. Why? Because encryption algorithms work with bytes, not Python dictionaries. The encrypted result is then stored in SQLite.

There's also something called a **nonce**. Every time I encrypt something, I generate a new, random 24-byte nonce. This is used alongside the encryption key during encryption and is needed again during decryption. It isn't a secret value, so we can safely store it alongside the encrypted data. However, it must not be reused with the same encryption key.

I also implemented a verification mechanism for the master password. Instead of storing the password itself or simply comparing it against a stored password, the application encrypts a known verification value using the derived key.

When someone tries to unlock the vault, the application attempts to decrypt that value. If it succeeds and the decrypted value matches what we expect, we know the correct master password was provided.

Clever, right? Well, it wasn't really my idea. AI suggested this approach, and it made perfect sense. So then he taught me how to implement it (yes, my AI identifies as a male. Fight me!), and now I have a new security "tactic" in my arsenal. Thanks, Chat!

I initially really wanted to test my knowledge of hashing by using it for the master password. But after a few TryHackMe rooms on hashing and doing some reading about rainbow tables and other attacks, I decided to explore encryption for this project instead.

This isn't to discredit hashing at all. Hashing is actually the standard approach for storing passwords because a properly configured password hash doesn't need to be reversible. I just wanted to explore a different approach and understand how encryption could be used in this situation. I also wanted to understand the risks involved in protecting a database containing sensitive information. So yeah, that was my thinking.

Of course, this doesn't eliminate offline password guessing. Someone who gets hold of the database could still attempt to guess the master password using the stored salt, Argon2id parameters and encrypted verification value. This is why using a strong master password and properly configuring Argon2id matter.

**So, what actually gets stored?**

The database stores the encrypted credentials, their nonces, the salt, the encrypted verification value and the Argon2id parameters.

It doesn't store the master password or the derived encryption key. The key is generated when I unlock the vault and exists in memory while the application is running.

**What I learned**

This project helped me understand the difference between hashing, key derivation and encryption, and why they serve different purposes.

I also got practical experience working with:

- **Python modules and application structure:** Honestly, I already understood most of this, but I got introduced to some new libraries.
- **SQLite and BLOB storage:** Storing encrypted data as binary values instead of readable text.
- **Secure random number generation:** Generating unpredictable salts and nonces. I normally used Python's `random` module, but now I've been introduced to the `secrets` library.
- **Argon2id:** Understanding how password-based key derivation works and why it is important.
- **Authenticated encryption:** Encrypting data while also being able to detect unauthorised modifications.
- **Nonces, salts and encryption keys:** Understanding what each one does and why they shouldn't be confused.
- **Error handling:** Making sure incorrect passwords and tampered encrypted data don't result in credentials being revealed.