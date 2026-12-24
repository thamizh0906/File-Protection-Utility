import hashlib

def calculate_hash(path):
    sha256 = hashlib.sha256()

    with open(path, "rb") as file:
        while True:
            data = file.read(4096)
            if not data:
                break
            sha256.update(data)

    return sha256.hexdigest()


original = input("Enter original file path: ")
decrypted = input("Enter decrypted file path: ")

hash1 = calculate_hash(original)
hash2 = calculate_hash(decrypted)

print("Original SHA-256:", hash1)
print("Decrypted SHA-256:", hash2)

if hash1 == hash2:
    print("SUCCESS: Files are identical!")
else:
    print("FAILED: Files are different!")
