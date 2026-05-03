import hashlib

n = int(input("How many passwords? "))

with open("data/hashed_passwords.txt", "w") as file:

    for i in range(n):

        password = input("Enter password: ")

        hashed = hashlib.sha256(password.encode()).hexdigest()

        file.write(hashed + "\n")

        print("Hash:", hashed)

print("Hashes saved successfully!")