import hashlib

def convert_text_to_sha1(text):
    return hashlib.sha1(text.encode('utf-8')).hexdigest()

def main():
    user_sha1 = input("Please enter the SHA-1 hash of the password you want to crack: ")
    cleaned_hash = user_sha1.strip().lower()

    with open("passwords.txt", "r", encoding="utf-8") as f:
        for line in f:
            password = line.strip()
            converted_sha1 = convert_text_to_sha1(password)

            if cleaned_hash == converted_sha1:
                print(f"Password found: {password}")
                return

    print("Password not found.")

if __name__ == "__main__":
    main()
