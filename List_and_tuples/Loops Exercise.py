import random
#
# people = []
#
# for count in range(0,3):
#     names = input("Enter the Name:\n")
#     people.append(names)
# print(people)
#
# random_name = random.choice(people)
#
# print(random_name)
#
# print("------------------------------")

colors = ["red","green","blue","yellow"]

flag = True

while flag:
    color = random.choice(colors)

    while True:
        guess_color = input("Guess what is the color? \n")
        if guess_color.lower() == color:
            print("You are correct! It's ",color)
            break
        else:
            print("try again!")

    decision = input("Do you want to play again?")
    if decision.lower() == "no":
        flag = False







