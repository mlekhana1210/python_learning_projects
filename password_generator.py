import random
letter=["a","b","c","d","e","f","g",'h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'
         "A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
numbers=['0','1','2','3','4','5','6','7','8','9','0',]
symbols=['!','@','#','$','%','^','&','*','(',')',]

print("Welcome to password_list Gnerator!")

print("")
n_letters=int(input("How many letters you want?/n:"))
n_number=int(input("How many numbers you want?/n:"))
n_Symbols=int(input("How many symbols you want?/n:"))

password_list=[]



for i in range(1,n_letters+1):
  char=random.choice(letter)
password_list+=char

for i in range(1,n_number+1):
  char=random.choice(numbers)
  password_list+=char

for i in range(1,n_Symbols+1):
  char=random.choice(symbols)
password_list+=char

password=""

for i in password_list:
  password+=i


print(len(password))
print(password)

if len(password)<4:

  print("normal password,Easy to crack!")

elif 4<len(password)>6:
 print("it's medium level")

elif len(password)>6:
   print("Hard")


print("")
again = input("Do you want to generate another password? (yes/no): ")

while again == "yes":

    n_letters = int(input("How many letters you want?\n:"))
    n_number = int(input("How many numbers you want?\n:"))
    n_Symbols = int(input("How many symbols you want?\n:"))

    password_list = []

    for i in range(1, n_letters + 1):
        char = random.choice(letter)
        password_list += char

    for i in range(1, n_number + 1):
        char = random.choice(numbers)
        password_list += char

    for i in range(1, n_Symbols + 1):
        char = random.choice(symbols)
        password_list += char

    password = ""

    for i in password_list:
        password += i

    print("Your password is:", password)

    again = input("Do you want to generate another password? (yes/no): ")

else:
    print("Thank you for using Password Generator! 🔐")



print("your password is:",password)




 