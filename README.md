# JWT Security Testing Toolkit

A collection of Python scripts for JWT (JSON Web Token) security testing and analysis. This toolkit includes tools for brute-forcing JWT secrets and forging tokens.

## Files

- `jwtdecrypt.py` - JWT brute-force decoder
- `forgedjwt.py` - JWT token forger
- `wordlist.txt` - Sample wordlist containing potential secrets

## Requirements

- Python 3.x
- PyJWT library: `pip install PyJWT`

## Usage

### JWT Decryption (Brute Force)

The `jwtdecrypt.py` script attempts to decode a JWT token by trying secrets from a wordlist:

```python
python jwtdecrypt.py
```

**Configuration:**
- Update `jwt_token` variable with your target JWT token
- Update `wordlist_path` to point to your wordlist file
- The script expects secrets to be base64-encoded in the wordlist

**Example Output:**
```
[+] Secret Found: bfa7e094b6e40404dcdb8b15f4bcd
[+] Payload: {'userId': 2, 'sub': 'teacher@gmail.com', 'iat': 1756458467, 'exp': 1756476467}
```

### JWT Token Forging

The `forgedjwt.py` script creates a new JWT token with a custom payload using a known secret:

```python
python forgedjwt.py
```

**Configuration:**
- Update `secret_key` with your discovered secret
- Modify `new_payload` dictionary with desired claims
- The script expects the secret to be base64-encoded

**Example Output:**
```
[+] Forged Token: eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJzZWFibHVuZHlAZXhhbXBsZS5jb20iLCJpYXQiOjE3NTYzNjc4OTksImV4cCI6MTc1NjQ3NjQ2N30.example_signature
```

## Wordlist Format

The wordlist should contain one potential secret per line. Secrets are expected to be base64-encoded strings. You can create your own wordlist by:

1. Converting potential secrets to base64: `echo -n "secret" | base64`
2. Adding them to your wordlist file

## Security Note

This toolkit is intended for educational purposes and authorized security testing only. Always ensure you have permission to test JWT implementations and never use these tools against systems you don't own or have explicit permission to test.

## JWT Vulnerabilities

Common JWT vulnerabilities this toolkit can help identify:

- **Weak Secrets**: Brute-forcible secrets using common words or short phrases
- **Algorithm Confusion**: None/HS256 switching attacks
- **Token Forgery**: Creating privileged tokens with discovered secrets
- **Key Reuse**: Same secret used across different applications

## Contributing

Feel free to submit issues or pull requests for improvements, additional features, or bug fixes.
