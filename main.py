import random
choices=["snake","water" ,"gun"]

number_of_rounds=int(input("enter no of round you want to play : "))
winning_count_of_myself=0
winning_count_of_users=0

for i in range(number_of_rounds):
    user_choice=random.choice(choices)
    my_choice=input("enter your choice snake or water or gun : ").lower()

    if my_choice==user_choice:
        print("match Draw!! Try again ")

    elif my_choice=="snake" and user_choice=="water":
        print("you win !!")
        winning_count_of_myself+=1
        print("user choice is: ",user_choice)
    elif my_choice=="water" and user_choice=="gun":
        print("you win !!")
        winning_count_of_myself+=1
        print("user choice is: ",user_choice)
    elif my_choice=="gun" and user_choice=="snake":
        print("you win !!")
        winning_count_of_myself+=1
        print("user choice is: ",user_choice)
    else:
        print("You loss!!")
        print("user choice is: ",user_choice)
        winning_count_of_users+=1

print(f"User wins {winning_count_of_users} times ")
print(f"You wins {winning_count_of_myself} times ")
if winning_count_of_myself>winning_count_of_users:
    print("FINALLY YOU WINS!!")
elif winning_count_of_users>winning_count_of_myself:
    print("FINALLY USERS WIN!!")
else:
    print("BOTH WINS EQUAL TIMES!!")