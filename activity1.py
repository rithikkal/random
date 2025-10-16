import random
playing = True
number=str(random.randint(10,20))

print("I will generate a number from 10 to 20, and you have to guess the number 1 digit at a time!")
print("The game ends when you get 1 hero!")
while playing: 
    guess=input("give me your best guess!")
    if number==guess:
        print("Correct! Awesome job!")
        print("The number was", number)
        break
    else:
        print("Incorrect! Keep trying!")