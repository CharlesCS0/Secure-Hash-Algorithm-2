#sha384

import hashlib
#imports hashing library for python

test = b"Hello World"
#stores data in bytes

result = hashlib.sha384(test, usedforsecurity=True)
#creates sha384 of the test data

print(result.hexdigest())
#prints the hash