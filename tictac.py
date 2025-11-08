import random

board={
    "1":" ",
    "2":" ",
    "3":" ",
    "4":" ",
    "5":" ",
    "6":" ",
    "7":" ",
    "8":" ",
    "9":" "
}

hasWon = False
foundEmpty = False 
goesFirst = "" 
goesSecond = ""

def printBoard():
    print(f"\n {board['1']} | {board['2']} | {board['3']} ")
    print("-----------")
    print(f" {board['4']} | {board['5']} | {board['6']} ")
    print("-----------")
    print(f" {board['7']} | {board['8']} | {board['9']} ")

def printGuide():
    print("\nPosition Guide:")
    print(" 1 | 2 | 3 ")
    print("-----------")
    print(" 4 | 5 | 6 ")
    print("-----------")
    print(" 7 | 8 | 9 ")


def makeMove(move):
    printGuide()
    position = input(f"Player {move}, you are {playerNames[move]} please give position:")
    is_valid = False
    while is_valid == False:
        is_valid = validmove(position)
        if is_valid == True:
            board[position] = playerNames[move]
            printBoard()
        else:
            position= input(f"Player {move}, pls enter a valid position")


def validmove(position):
    if position in board and board[position] == " ":
        return True
    else:
        return False
    

playerList=[True, False]
playerNames = {}
 
def player():
    goesfirst = names()
    chosen = input("Choose x or o:")
    if chosen.lower() == 'x':
        print(goesfirst, "You have chosen X and you will go first")
        playerNames["x"] = goesfirst
        playerNames["o"]= goesSecond
        playerNames[goesFirst] = "x"
        playerNames[goesSecond] = "o"
       
        # return True
    elif chosen.lower() == 'o':
        print(goesfirst, "You have chosen O and you will go first")
        playerNames["o"] = goesfirst
        playerNames["x"]= goesSecond
        playerNames[goesFirst] = "o"
        playerNames[goesSecond] = "x"
    else:
        print("We will give u random choice ")
        choice= random.choice(playerList)
        if choice == True:
            print(goesfirst, "You have been given X and you will go first")
            playerNames["x"] = goesfirst
            playerNames["o"]= goesSecond
            playerNames[goesFirst] = "x"
            playerNames[goesSecond] = "o"
        else:
            print(goesfirst, "You have been given O and you will go first")
            playerNames["o"] = goesfirst
            playerNames["x"]= goesSecond
            playerNames[goesFirst] = "o"
            playerNames[goesSecond] = "x"
      

def check():
    global hasWon
    global foundEmpty
    foundEmpty = False

    if board["1"]== "x" and board["2"]== "x" and board["3"]== "x" or board["1"]== "o" and board["2"]== "o"  and board["3"]== "o":
        if board["1"] == "x":
            print(f"{playerNames['x']} has won!")
        else:
            print(f"{playerNames['o']} has won")
        hasWon = True
        return
    
    if board["4"]== "x" and board["5"]== "x" and board["6"]== "x" or board["4"]== "o" and board["5"]== "o"  and board["6"]== "o":
        if board["5"] == "x":
            print(f"{playerNames['x']} has won!")
        else:
            print(f"{playerNames['o']} has won")
        hasWon = True 
        return
    if board["7"]== "x" and board["8"]== "x" and board["9"]== "x" or board["7"]== "o" and board["8"]== "o"  and board["9"]== "o":
        if board["7"] == "x":
            print(f"{playerNames['x']} has won!")
        else:
            print(f"{playerNames['o']} has won")
        hasWon = True
        return
    if board["1"]== "x" and board["4"]== "x" and board["7"]== "x" or board["1"]== "o" and board["4"]== "o"  and board["7"]== "o":
        if board["1"] == "x":
            print(f"{playerNames['x']} has won!")
        else:
            print(f"{playerNames['o']} has won")
        hasWon = True
        return            

    if board["2"]== "x" and board["5"]== "x" and board["8"]== "x" or board["2"]== "o" and board["5"]== "o"  and board["8"]== "o":
        if board["2"] == "x":
            print(f"{playerNames['x']} has won!")
        else:
            print(f"{playerNames['o']} has won")
        hasWon = True
        return
    if board["3"]== "x" and board["6"]== "x" and board["9"]== "x" or board["3"]== "o" and board["6"]== "o"  and board["9"]== "o":
        if board["3"] == "x":
            print(f"{playerNames['x']} has won!")
        else:
            print(f"{playerNames['o']} has won")
        hasWon = True
        return
    if board["3"]== "x" and board["5"]== "x" and board["7"]== "x" or board["3"]== "o" and board["5"]== "o"  and board["7"]== "o":
        if board["3"] == "x":
            print(f"{playerNames['x']} has won!")
        else:
            print(f"{playerNames['o']} has won")
        hasWon = True
        return           
    if board["1"]== "x" and board["5"]== "x" and board["9"]== "x" or board["1"]== "o" and board["5"]== "o"  and board["9"]== "o":
        if board["1"] == "x":
            print(f"{playerNames['x']} has won!")
        else:
            print(f"{playerNames['o']} has won")
        hasWon = True
        return    
    for key in board: 
        if board[key]== " ":
            foundEmpty = True
            break

    if foundEmpty == False:
        print("It is a tie.")
        hasWon = True
        


def names():
    global goesFirst, goesSecond
    playersName1= input("Please enter first player name:")
    playersName2= input("Please enter second player name:")
    choice = random.choice([playersName1, playersName2]) 
    if playersName1 == choice:
        goesFirst = playersName1
        goesSecond = playersName2
    else:
        goesFirst = playersName2
        goesSecond = playersName1
    print(choice, "goes first and picks X or O")
    return choice

player()
player1 = True
running = True
while running == True:
    while hasWon == False:
        if player1== True:
            makeMove(goesFirst)
        else:
            makeMove(goesSecond)
        player1 = not player1
        check()
    choice= input("Do you want to play again? Yes/No")
    if choice == "Yes" or choice.lower() == "yes":
        for numbers in board:
            board[numbers]= " "
        hasWon= False
        foundEmpty = False
        player1 = player()
    else:
        break


  















    



 


