import random
import string
password = []
i=0
while i <= 7 :
    password.append(random.choice(string.ascii_lowercase))
    i +=1
password = "".join(password)
for p in password:
    print(p)
print(password)