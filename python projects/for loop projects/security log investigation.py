logs = [
    "admin - success",
    "bob - failed",
    "alice - success",
    "bob - failed",
    "admin - failed",
    "bob - failed"
]
failed_attempts = {
    "admin" : 1,
    "bob"   : 3
}

count = 0
highest = 0
for log in logs:
    if log.endswith("failed"):
        print(f"Usernames that have failed : {log}")
        count += 1
print(max(failed_attempts))
print(f"Total number of failed login attempts : {count}")

# user with most failed attempts
#print(max(f"User with most failed attempts : {count}"))