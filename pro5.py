# Password generator

import random
letters = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z',
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
]
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','#','$','%','&','(',')','*','+']

print("Welcome to the Pypassword Generator :)")

n_letters=int(input("how many letters would you like in your password:\n"))
n_symbols=int(input("how many symbols would you like?\n"))
n_numbers=int(input("how many numbers would you like?\n"))

#easy level

password=""
#4=1 2 3 4 range(1,5)
for char in range(0, n_letters):
   password +=random.choice(letters)
   

for char in range(0,n_symbols):
   password +=random.choice(symbols)

for char in range(0,n_numbers):
   password +=random.choice(numbers)
   
print(password)

# hard-level

password_list=[]
#4=1 2 3 4 range(1,5)
for char in range(0, n_letters):
   password_list +=random.choice(letters)
   

for char in range(0,n_symbols):
   password_list +=random.choice(symbols)

for char in range(0,n_numbers):
   password_list +=random.choice(numbers)

print(password_list)   
random.shuffle(password_list)
print(password_list)

password=""
for char in password_list:
   password += char

print(f"your password is: {password}:")   