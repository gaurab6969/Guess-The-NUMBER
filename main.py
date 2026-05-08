import random
n=random.randint(1,100)
a=-1
guesses=0
while(a != n):
    guesses +=1
    a=int(input("Guess the number: "))
    if(a >n):
        print("Too high! Try again nigga.")
    elif(a<n):
        print("Too low! Try again nigga.")

print(f"Congratulations Madafaka!!! You guessed the number {n} correctly in {guesses} guesses.")



# import random
# n=random.randint(1,100)
# a=-1
# guesses=1
# while(a != n):
#     a=int(input("Guess the number: "))
#     if(a>n):
#         print("Too high! Try again nigga.")
#         guesses+=1
#     elif(a<n):
#         print("Too low! Try again nigga.")
#         guesses+=1

# print(f"Congratulations Madafaka!!! You guessed the number {n} correctly in {guesses} guesses.")