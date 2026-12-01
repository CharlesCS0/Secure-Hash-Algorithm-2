#sha224

import hashlib
#imports hashing library for python

test = b"Hello World"
#stores data in bytes

result = hashlib.sha224(test, usedforsecurity=True)
#creates sha224 of the test data

print(result.hexdigest())
#prints the hash