from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)

password = "Password123!"

hashed = hash_password(password)

print("HASH:")
print(hashed)

print()

print(
    "VERIFY:",
    verify_password(password, hashed),
)

print()

print("TOKEN:")
print(create_access_token("admin@example.com"))
