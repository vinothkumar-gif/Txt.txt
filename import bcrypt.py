import bcrypt

# 1. Take the password from user
password = "MySecurePassword123!"  # example
password_bytes = password.encode('utf-8')

# 2. Generate salt
salt = bcrypt.gensalt(rounds=12)  # rounds=12 is standard

# 3. Hash the password
hashed_password = bcrypt.hashpw(password_bytes, salt)

print("Hashed password:", hashed_password.decode('utf-8'))