import hashlib
text ="Hello"
result = hashlib.sha256(text.encode()).hexdigest()
print(result)