passwords = [
    "hello123",
    "admin",
    "Secure@123",
    "12345",
    "Python@2026"
]
count = 0
for password in passwords :
    if len(password) > 8 :
        print(f"Password acceptable - {password}")
     
    else:
        print(f"Weak password - {password}")
        count += 1
print(f"No.of weak passwords is:{count}")
 