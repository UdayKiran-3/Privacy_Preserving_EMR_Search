from cryptography.fernet import Fernet
import hashlib
from sentence_transformers import SentenceTransformer

# # encryption key
# key = Fernet.generate_key()
# cipher = Fernet(key)

from cryptography.fernet import Fernet

key = b'fCzfrVkYUte721YWgmeiXLTElmdtCAQJaHbheKjK85o='
cipher = Fernet(key)

model = SentenceTransformer('all-MiniLM-L6-v2')

def encrypt_data(text):
    return cipher.encrypt(text.encode()).decode()

def decrypt_data(text):
    return cipher.decrypt(text.encode()).decode()

def hash_keyword(keyword):
    return hashlib.sha256(keyword.encode()).hexdigest()

def get_embedding(text):
    return model.encode(text).tolist()