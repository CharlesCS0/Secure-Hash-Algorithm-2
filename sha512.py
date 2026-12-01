#sha512

import hashlib
#imports hashing library for python

test = b"Hello World"
#stores data in bytes

result = hashlib.sha512(test, usedforsecurity=True)
#creates sha512 of the test data

print(result.hexdigest())
#prints the hash