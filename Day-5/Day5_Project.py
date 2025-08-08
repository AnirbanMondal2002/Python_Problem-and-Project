# Password Generator:
import random
alpha = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','a','q','r','s','t','u','v','w','x','y','z']
sym = ['!','@','#','$','%','*','&']
num = ['1','2','3','4','5','6','7','8','9']

a = int(input("How many alpthabet you want for Generating password? "))
s = int(input("How many symbol you want for Generating password? "))
n = int(input("How many number you want for Generating password? "))

password = []

for char in range(1, a+1):
    password += random.choice(alpha)
for char in range(1, s+1):
    password += random.choice(sym)
for char in range(1,n+1):
    password += random.choice(num)
#print(password)
random.shuffle(password)
#print(password)    

Pass = ""
for char in password:
    Pass += char

print(f"The Generated Strong password is: {Pass}")
