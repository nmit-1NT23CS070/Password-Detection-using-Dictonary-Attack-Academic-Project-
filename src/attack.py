import hashlib

def dictionary_attack():

    with open("data/hashed_passwords.txt", "r") as hf:
        hashes = hf.read().splitlines()

    with open("data/wordlist.txt", "r") as wf:
        words = wf.read().splitlines()

    cracked = []

    for h in hashes:

        found = False

        for word in words:

            hashed_word = hashlib.sha256(word.encode()).hexdigest()

            if hashed_word == h:

                print("Password Found:", word)

                cracked.append(word)

                found = True
                break

        if not found:
            print("Password Not Found")

    with open("output/cracked.txt", "w") as out:

        for password in cracked:
            out.write(password + "\n")