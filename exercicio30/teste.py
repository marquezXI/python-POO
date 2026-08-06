from hashlib    import sha256

#sha = secure hash algorithm
texto ='Coração'
cod = texto.encode('utf-8')
hash = sha256(cod).hexdigest()

print(hash)