''' 
-1 for rock
0 for paper
1 for scizzors
'''

import random

computer = random.randint(-1,1)
UserNum = input("press r for rock \n" \
"press p for paper \n" \
"press s for scizzors  ")
dictChoice = {
    "r":-1,
    "p":0,
    "s":1
}
reversedict = {
    -1: "rock",
    0: "paper",
    1: "scizzors"
}
UserChoice = dictChoice[UserNum]
print(f"computer chooses {reversedict[computer]}")
if(computer == UserChoice):
    print("tie")
elif(computer == -1 and UserChoice == 0):
    print("you wins")
elif(computer == -1 and UserChoice == 1):
    print("you loose")
elif(computer == 0 and UserChoice == -1):
    print("you loose")
elif(computer == 0 and UserChoice == 1):
    print("you wins")
elif(computer == 1 and UserChoice == 0):
    print("you loose")
elif(computer == 1 and UserChoice == -1):
    print("you wins")