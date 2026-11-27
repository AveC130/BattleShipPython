'''
Project: Battle Ship With Twist
Made by: Sarvesh Sundar and Avery Chen
'''

# ----------------- Imports Start -----------------

import random, time  # Set board and time
import hashlib  # hashing for password
import sys  # Used for system exit
import getpass # Used for secret password
import ctypes
import os
import time

# ----------------- Imports Break -----------------

if os.name == "nt":
    import msvcrt
else:
    import termios
    import tty

# ----------------- Imports Break -----------------

#Allow the user to play without secret.py file
#Dont remove the "# type: ignore". It wont break it, its just for looks
    
try:
    from secret import PASSWORD_HASH, SALT # type: ignore
except ModuleNotFoundError:
    PASSWORD_HASH = None
    SALT = None
    
# ------------------ Imports End ------------------

# ------------------ Main Start ------------------

#Starting of game
def main():
    #runner = True
    #devMode = False
    #sandboxMode = False
    runner, sandboxMode, devMode = introScreen()
    while runner:
        cls()
        gameBoard, fleet, islands = setRandomShips(newBoard(), sandboxMode)
        score = 0
        printBoard(gameBoard, devMode)
        printShips(fleet)
        printPoints(score)
        upos, exitCheck = getUserPosition()
        while not checkBoard(gameBoard, exitCheck):
            for i in upos:
                if str(i).isalpha():
                    bposx = ord(i) - 65
                elif str(i).isdigit():
                    bposy = int(i) - 1
            score += hitShip(gameBoard, bposx, bposy, fleet, islands)
            time.sleep(1.5)
            cls()
            printBoard(gameBoard, devMode)
            if checkBoard(gameBoard, exitCheck) or islandChecker(islands):
                break
            printShips(fleet)
            printPoints(score)
            upos, exitCheck = getUserPosition()

        #Ending of the game
        cls()
        if islandChecker(islands):
            defeat()
            time.sleep(2)
            print("You hit all islands! you lost :(")
            time.sleep(.5)
            print("Your Total ", end="")
            printPoints(score)
            time.sleep(3)
            cls()
            print("Thanks for playing!")
            time.sleep(2)
        elif exitCheck != -1:
            celebration()
            time.sleep(.5)
            print("You Sunk All The Ships!")
            time.sleep(1)
            print("Your Total ", end="")
            printPoints(score)
            time.sleep(3)
            cls()
            print("Thanks for playing!")
            time.sleep(2)
        else:
            exitingLine()
        runner, sandboxMode, devMode = introScreen()

#Loading "VICTORY!" banner line by line then wavy blue color 
def celebration():
    banner = r"""

    ██╗   ██╗██╗ ██████╗████████╗ ██████╗ ██████╗ ██╗   ██╗██╗
    ██║   ██║██║██╔════╝╚══██╔══╝██╔═══██╗██╔══██╗╚██╗ ██╔╝██║
    ██║   ██║██║██║        ██║   ██║   ██║██████╔╝ ╚████╔╝ ██║
    ╚██╗ ██╔╝██║██║        ██║   ██║   ██║██╔══██╗  ╚██╔╝  ╚═╝
     ╚████╔╝ ██║╚██████╗   ██║   ╚██████╔╝██║  ██║   ██║   ██╗
      ╚═══╝  ╚═╝ ╚═════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚═╝
    """
    
    lines = banner.strip("\n").splitlines()
    colors = [17, 18, 19, 20, 26, 27, 32, 33, 39, 45, 51, 87] #navy to teal to cyan

    #Loading "VICTORY!" Banner line by line
    for line in banner.strip("\n").splitlines():
            print(line)
            time.sleep(.2)
        
    #Code for waving color
    frames = 33  # how many times the wave shifts before stopping
    for offset in range(frames):
        cls()  # clear screen each frame
        for row, line in enumerate(lines):
            color = colors[(row + offset) % len(colors)]
            print(f"\033[38;5;{color}m{line}\033[0m")
        time.sleep(.1)
    cls()
    print(banner.strip("\n"))

#Loading "DEFEAT!" Banner line by line
def defeat():
    banner = r"""
    ██████╗ ███████╗███████╗███████╗ █████╗ ████████╗██╗
    ██╔══██╗██╔════╝██╔════╝██╔════╝██╔══██╗╚══██╔══╝██║
    ██║  ██║█████╗  █████╗  █████╗  ███████║   ██║   ██║
    ██║  ██║██╔══╝  ██╔══╝  ██╔══╝  ██╔══██║   ██║   ╚═╝
    ██████╔╝███████╗██║     ███████╗██║  ██║   ██║   ██╗
    ╚═════╝ ╚══════╝╚═╝     ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝
"""
    #Code to load line by line
    for line in banner.strip("\n").splitlines():
        print(line)
        time.sleep(.4)

# ------------------ Main End ------------------

# ------------------ Determine Hit/User Decision Start ------------------

#Gets user position and checks if its vaild
def getUserPosition():

    '''
    Takes a user input, checks if it is valid, and returns the full user value as a string,
    just the X position on the board, and the Y position on the board.
    '''

    COLUMN_LABELS = "ABCDEFGHIJ"
    pos = input("Enter position to hit (e.g. A5, -1 to quit): ").strip().upper()
    while not len(pos) <= 3:
        rmLine()
        pos = input("Invalid position! Enter position to hit (e.g. A5, -1 to quit): ").strip().upper()
    validPoint = True
    while validPoint:
        if pos != "-1":
            posList = splitLetterNumber(pos)
            if isinstance(posList[0], str) and posList[0].isalpha() and isinstance(posList[1], int) and 1 <= posList[1] <= 10:
                if posList[0] != "-1" and posList[0] in COLUMN_LABELS and int(posList[1]) <= 10 and int(posList[1]) >= 1:
                    exitCheck = 0
                    validPoint = False
                else:
                    rmLine()
                    pos = input("Invalid position! Enter position to hit (e.g. A5, -1 to quit): ").strip().upper()
            else:
                rmLine()
                pos = input("Invalid position! Enter position to hit (e.g. A5, -1 to quit): ").strip().upper()
        else:
            posList = []
            exitCheck = -1
            validPoint = False
    easterEggs(posList)
    return posList, exitCheck

#Vailidate user input
def splitLetterNumber(value: str):

    '''
    Splits a string value given to it into letters and numbers
    and returns the values as a list.
    If there isnt any letters present, then it will return X as a placeholder value.
    '''

    letters = "".join(ch for ch in value if ch.isalpha())
    numbers = "".join(ch for ch in value if ch.isdigit())
    if not letters or letters > "J":
        letters = "X"
    else:
        letters = letters
    numbers = int(numbers) if numbers else 99
    return [letters, int(numbers)]

#Determine if ship has been hit, missed, or same spot has been entered
def hitShip(board, bposx, bposy, fleet, islands):

    '''
    Takes the board and the position of the hit as input,
    and updates the board whether the hit was successful or not.
    If the position has already been hit or missed, it prints the user accordingly.
    '''



    score = 0
    if board[bposy][bposx] == "1": 
        print("Hit!")
        board[bposy][bposx] = "2"  # Mark as hit
        score+= shipManager(board, fleet, bposx, bposy)
        return score
    elif board[bposy][bposx] == "2":
        print("You already hit this position. Try again.")
        return score
    elif board[bposy][bposx] == "3":
        print("You already missed this position. Try again.")
        return score
    elif board[bposy][bposx] == "4":
        print(f"You hit an island! (-{islands[1]} points)")
        score -= islandsManager(board, islands, bposx, bposy)
        board[bposy][bposx] = "5"  # Mark as hit
        return score
    else:
        print("Miss!")
        board[bposy][bposx] = "3"  # Mark as miss
        return score

#Checks board
def checkBoard(board, checkVar):

    '''
    Checks the entire board and returns True
    if all ships have been sunk (i.e., no "1" remains on the board),
    or if the user has chosen to quit the game (checkVar == "-1").
    '''

    if checkVar == -1:
        return True
    for row in board:
        for cell in row:
            if cell == "1":
                return False      
    return True

#Checks isladn
def islandChecker(islands):
    for i in range(3, len(islands)):
        if islands[i] != -1:
            return False
    return True
    
#Island positions
def islandsManager(board, islands, bposx, bposy):
    score = 0
    if board[bposy][bposx] == "4":
        for i in range(3, len(islands), 2):
            if islands[i] == bposx and islands[i + 1] == bposy:
                islands[i] = -1
                islands[i + 1] = -1
                score = islands[1]
                break
    time.sleep(1)            
    return score

# Control ships and gives points based on hit and sunk
def shipManager(board, fleet, bposx, bposy):
    score = 0
    if board[bposy][bposx] == "2":
        for ship in fleet:
            for l in range(2, len(ship), 2):
                if ship[l] == bposx and ship[l + 1] == bposy:
                    ship[l] = -1
                    ship[l + 1] = -1
                    score += 100 
                    alive = ship[1]
                    sunk = True
                    for pos in range(2, len(ship), 2):
                        if ship[pos] != -1 or ship[pos + 1] != -1:
                            sunk = False
                            break
                    ship[1] = not sunk
                    if alive and not ship[1]:
                        print("You sunk a ship! (extra 50 points)")
                        score += 50
                        time.sleep(1)
                    return score
    return score

# ------------------ Determine Hit/User Decision End ------------------

# ------------------ Main Screen (User Inputs) Start ------------------

#Main Screen, user decision on what to do
def introScreen():
    
    '''
    Guides user into chosing what mode to play the game in,
    and returns two booleans to determine if the game should continue running or not
    and whether to run it on developer mode.
    '''
    
    cls()
    check = 0
    print("Welcome to Battleship the game!\n")
    while check != 2:
        check = select_option(["New Game", "Exit", "Instructions", "Sandbox Mode"])
        if check == 'New Game':
            return startGame()
        elif check == 'Exit':
            exit()
        elif check == 'Instructions':
            instructionScreen()
        elif check == 'Sandbox Mode':
            return sandboxMode()
        else:
            cls()
            print("Enter Valid Number!")
            time.sleep(2)
            cls()

# start new game
def startGame():
    sandboxMode = False
    devMode = False
    cls()
    loadingGame()
    print()
    return True, sandboxMode, devMode

# exit
def exit():
    cls()
    exitingGame()
    rmLine()
    time.sleep(1)
    sys.exit()

# instructions
def instructionScreen():
    devMode = False
    cls()
    loadingInstruction()
    cls()
    print("━━━━━━━━━━━━ Instructions for Battleship ━━━━━━━━━━━━") 
    print()
    print("- Try to sink all enemy ships.")
    print("- Enter coordinates to attack (e.g., A5).")
    print("- '\U0001F7E6' represents empty fields, '\U0001F7E5' represents a hit, '\U0001F7E7' represents an island hit, '\U00002B1C' represents a miss.")
    print()
    print("━━━━━━━━━━━━ Instructions for Battleship ━━━━━━━━━━━━")
    time.sleep(2)
    print()
    return True, devMode

# sandbox mode
def sandboxMode():
    sandboxMode = True
    devMode = False
    cls()
    devCheck = True
    while devCheck:
        check = input("Do you want to enable Developer Mode? (password required) Yes/No : ").lower().strip()
        if check == "yes":
            if passwordCheck():
                cls()
                print("Developer Mode activated. Ships and islands will be visible on the board as '\U0001F7E9' and '\U0001F7EB' respectively.")
                time.sleep(3)
                rmLine()
                devMode = True
                loadingSandboxMode()
                return True, sandboxMode, devMode
            else:
                return False, sandboxMode, devMode
        elif check == "no":
            rmLine()
            loadingSandboxMode()
            return True, sandboxMode, devMode
        else:
            rmLine()
            print("Please enter a valid entry. ", end="")

#Checks password
def passwordCheck():

    if PASSWORD_HASH is None or SALT is None:
        cls()
        print("Developer Mode Is Unavailable At This Time!")
        rmLine()
        time.sleep(3)
        introScreen()
        return False
    
    cls()
    # getpass library takes in user input without visibly showing it in terminal (good for security)
    password = getpass.getpass("Please enter your password: ")
    attempt = 1
    while attempt <= 3:
        if hashPassword(password, SALT) == PASSWORD_HASH:
            print("Password valid!")
            time.sleep(2)
            rmLine()
            print("Welcome developer!")
            time.sleep(1.5)
            rmLine()
            return True
        else:
            if attempt <3: # :3  
                cls()
                print("Invalid password. Please try again.")
                password = getpass.getpass("Please enter your password: ")
                attempt += 1
            else:
                attempt += 1
    cls()
    print("Too many failed attempts. ", end="")
    exitingGame()
    rmLine()
    return False

#Password hashing
def hashPassword(password, SALT): 

    '''
    Password hashing algorithm for developer password
    parameters: str returns: str (hex digest)
    '''

    return hashlib.sha256((SALT + password).encode("utf-8")).hexdigest() 

# ------------------ Main Screen (User Inputs) End ------------------

# ------------------ Loading Screen Start ------------------

#Loads sandbox visuals
def loadingSandboxMode(): 
    print(f'Loading Sandbox Environment', end='', flush=True)
    for i in range(3):
        print('.', end='',flush=True)
        time.sleep(.7)
    print()
    rmLine()
    print('Sandbox Environment Loaded Successfully!')
    time.sleep(.7)

#Loading game visuals
def loadingGame():

    '''
    Qol: swapped print() statement with rmLine() 
    '''
    print(f'Loading Game', end='', flush=True)
    for i in range(3):
        print('.', end='',flush=True)
        time.sleep(.7)
    print()
    rmLine()
    print('Game Loaded Successfully!')
    time.sleep(.7)

#Exiting game visuals
def exitingGame(): 

    '''
    Qol: swapped print() statement with rmLine() 
    '''
    
    print(f'Exiting', end='', flush=True)
    for i in range(3):
        print('.', end='', flush=True)
        time.sleep(.5)
    print()
    rmLine()
    print('Thanks For Playing!')
    # time.sleep(1) moved to function exit() for universalizing this function

#Loading instruction visuals
def loadingInstruction(): 

    '''
    Qol: swapped print() statement with rmLine() 
    '''

    print(f'Loading Instructions', end='', flush=True)
    for i in range(3):
        print('.', end='', flush=True)
        time.sleep(.7)
    print()
    rmLine()
    print('Instructions Loaded Successfully!')
    time.sleep(1)
    print()

#Exiting visuals
def exitingLine(): 
    print(f'Exiting', end='', flush=True)
    for i in range(3):
        print('.', end='', flush=True)
        time.sleep(.5)
    print()
    rmLine()

def easterEggs(upos):
    if len(upos) != 0:
        if upos[0].lower() == "a" and upos[1] == 10:
            print("BRRRRRRRRT!")
            time.sleep(1)
        elif upos[0].lower() == "c" and upos[1] == 4:
            print("BOOOOOOM!!!")
            time.sleep(1)
        elif upos[0].lower() == "d" and upos[1] == 6:
            print("Roll for damage...")
            time.sleep(1)
        elif upos[0].lower() == "f" and upos[1] == 1:
            print("VRRRROOOOOM!!")
            time.sleep(1)
        elif upos[0].lower() == "f" and upos[1] == 4:
            print("Nice Jet!")
            time.sleep(1)
        elif upos[0].lower() == "f" and upos[1] == 10:
            print("Vroom?")
            time.sleep(1)
        elif upos[0].lower() == "g" and upos[1] == 2:
            print("E-sports?")
            time.sleep(1)
        elif upos[0].lower() == "h" and upos[1] == 8:
            print(":(")
            time.sleep(1)
        elif upos[0].lower() == "i" and upos[1] == 7:
            print("Nice car!")
            time.sleep(1)
        elif upos[0].lower() == "i" and upos[1] == 9:
            print("Flagship!")
            time.sleep(1)

# ------------------ Loading Screen End --------------------

# ------------------ Creating Board Start ------------------

#Create a board
def newBoard():

    '''
    Generates a new 10x10 board with all positions initialized to the integer 0 (empty).
    '''
    
    board = []
    for i in range(10):
        row = []
        for j in range(10):
            row.append("0")
        board.append(row)
    return board

#Determine placement of ships on board
def setRandomShips(board, sandboxMode):

    '''
    Places ships of varying sizes randomly on the board without overlapping,
    then places each island on the board without overlapping the ships,
    and returns the updated board.
    
    Each ship hits are worth 100 points, with 50 points given when sunk an entire ship.
    Each ship list within fleet will contain all these information in order:
    The first position (the value at position 0) will always be the size of the ship;
    The second position (The value at position 1) will always be its status (True for alive, False for sunk);
    Locations of each ship positions (position x, position y, position 2 x, position 2 y, ... position n x, position n y.).

    The island list consists of all these information in order:
    The first position (the value at position 0) will always be the number of islands;
    The second position (the value at position 1) will always be a boolean value that determines if all islands were hit or not;
    The third position (the value at position 2) will always be the point value of each position;
    Locations of each island positions (position x, position y, position 2 x, position 2 y, ... position n x, position n y.).

    Each island's score value is determined based on the total points value of all the ships using this simple formula:

    island score = total score of all ship values (sum of all ship sizes x 100) / number of islands


    '''
    # Default ship sizes

    ship1 = [2, True]
    ship2 = [2, True]
    ship3 = [3, True]
    ship4 = [4, True]
    ship5 = [5, True]

    fleet = [ship1, ship2, ship3, ship4, ship5] # Default fleet

    islands = [5]  # Default islands

    if sandboxMode:
        temp = True
        while temp:
            checkCustom = input("Do you want to choose your own ships instead of default ships? (yes/no): ")
            rmLine()
            if checkCustom.strip().lower() == "yes":
                fleet = fleetMaker(board, fleet, True) # sandbox custom fleet
                temp = False
            elif checkCustom.strip().lower() == "no":
                fleet = fleetMaker(board, fleet, False)
                temp = False
            else:
                print("Invalid option. ", end="")
    else:
        fleet = fleetMaker(board, fleet, False)
    
    islandMaker(islands, sandboxMode, board, fleet)

    return board, fleet, islands

#Creates fleet and populates each ship in fleet with information (size, (boolean sunk or afloat), positions of the ship in x, y order)
def fleetMaker(board, fleet, ifCustom):
    if ifCustom:
        fleet = fleetSizer()
    for ship in fleet:
        placed = False
        while not placed:
            posx = random.randint(0, 9)
            posy = random.randint(0, 9)
            direction = random.choice(['up', 'down', 'left', 'right'])
            if canPlaceShip(board, posx, posy, ship[0], direction):
                placeShip(board, posx, posy, ship, direction)
                placed = True
    return fleet

#Determines how many ships and how big each ship is (user input)
def fleetSizer():
    fleet = []
    check = True
    while check:
        shipCount = str(input("How many ships do you want? (min - 1 | max - 6): ")).strip()
        if shipCount.isdigit():
            shipCount = int(shipCount)
            if 1 <= shipCount <= 6:
                check = False
            else:
                rmLine()
                print("Enter a valid value. ", end="")
        else:
            rmLine()
            print("Enter a valid value. ", end="")
    for i in range(shipCount):
        check = True
        while check:
            shipSize = str(input(f"Please enter size of the ship {i+1} (min - 2 | max - 5): ")).strip()
            if shipSize.isdigit():
                shipSize = int(shipSize)
                if 2 <= shipSize <= 5:
                    fleet.append([int(shipSize), True])
                    check = False
                else:
                    rmLine()
                    print("Enter a valid value. ", end="")
            else:
                rmLine()
                print("Enter a valid value. ", end="")
    cls() # clears screen to remove prompts of ships
    return fleet

#Determine if ship is placeable
def canPlaceShip(board, posx, posy, ship, direction):

    '''
    Takes the board, position, ship size, and direction as input
    and returns True if the ship can be placed at the specified position
    and direction without going out of bounds or overlapping with existing ships.
    Otherwise, it returns False.
    '''

    if direction == 'up':
        if posy - ship + 1 < 0:
            return False
        for i in range(ship):
            if board[posy - i][posx] == "1":
                return False
    elif direction == 'down':
        if posy + ship > 10:
            return False
        for i in range(ship):
            if board[posy + i][posx] == "1":
                return False
    elif direction == 'left':
        if posx - ship + 1 < 0:
            return False
        for i in range(ship):
            if board[posy][posx - i] == "1":
                return False
    elif direction == 'right':
        if posx + ship > 10:
            return False
        for i in range(ship):
            if board[posy][posx + i] == "1":
                return False
    return True

#Places the ship in the location
def placeShip(board, posx, posy, ship, direction):

    '''
    Places a ship on the board at the specified position and direction.
    '''
    
    if direction == 'up':
        for i in range(ship[0]):
            board[posy - i][posx] = "1"
            ship.append(posx)
            ship.append(posy-i)
    elif direction == 'down':
        for i in range(ship[0]):
            board[posy + i][posx] = "1"
            ship.append(posx)
            ship.append(posy+i)
    elif direction == 'left':
        for i in range(ship[0]):
            board[posy][posx - i] = "1"
            ship.append(posx-i)
            ship.append(posy)
    elif direction == 'right':
        for i in range(ship[0]):
            board[posy][posx + i] = "1"
            ship.append(posx+i)
            ship.append(posy)

# Makes island list and populates them with information: 
# (number of islands, point value of each island, boolean for if all islands hit, position for the islands in x, y order)
def islandMaker(islands, sandboxMode, board, fleet):
    '''
    calculates the points value for each island and gives it to islands list at location 1
    adds the location of each islands in posx, posy, ... way
    '''
    if sandboxMode:
        cls()
        temp = True
        while temp:
            checkCustom = input("Do you want custom number of islands instead of default islands (5)? (yes/no): ")
            rmLine()
            if checkCustom.strip().lower() == "yes":
                temp2 = True
                limit = 100
                for i in board:
                    for j in i:
                        if j == "1":
                            limit -= 1
                limit = int(limit/2)
                while temp2:
                    print(f"Please enter the number of islands you want (limit is {limit}): ", end="")
                    numRepeat = input().strip()
                    rmLine()
                    if numRepeat.isdigit():
                        numRepeat = int(numRepeat)
                        if 1 <= numRepeat <= limit:
                            islands[0] = numRepeat
                            islandValue(fleet, islands)
                            islandPlotter(board, islands)
                            temp2 = False
                        else:
                            print("Invalid number. ", end="")
                    else:
                        print("Invalid entry. ", end="")
                temp = False
            elif checkCustom.strip().lower() == "no":
                islandValue(fleet, islands)
                islandPlotter(board, islands)
                temp = False
            else:
                print("Invalid option. ", end="")
    else:
        islandValue(fleet, islands)
        islandPlotter(board, islands)

# Appends islands list point value for each island and a boolean for if all islands hit
def islandValue(fleet, islands):
    totalShipValue = 0
    islandValue = 0
    for i in fleet:
        for j in range(i[0]):
            totalShipValue += 100
    islandValue = int(totalShipValue/islands[0])
    islands.append(islandValue)
    islands.append(False)

# Plots valid islands and stores inside islands list in x, y order based on the islands size position (islands[0])
def islandPlotter(board, islands):
    for _ in range(islands[0]):
        while True:
            posx = random.randint(0, 9)
            posy = random.randint(0, 9)
            if board[posy][posx] == "0":
                board[posy][posx] = "4"
                islands.append(posx)
                islands.append(posy) 
                break

#Prints the outline and the board along with the colors
def printBoard(gameBoard, devMode):

    '''
    Prints the current state of the game board to the console.
    If devMode is True, ships will be visible on the board as "T".
    Otherwise, ships will be hidden and represented as "O".
    '''

    COLUMN_LABELS = "ABCDEFGHIJ"
    ROW_LABELS = range(1, 11)
    print("   ┃ " + " ".join(COLUMN_LABELS))   # Spaces inbetween letter 
    print("━━━╋━━━━━━━━━━━━━━━━━━━━━┫") #Border

    for row_label, row in zip(ROW_LABELS, gameBoard):
        print(f"{row_label:2} ┃ ", end="")
        for column in row:
            if column == "0":
                print("\U0001F7E6", end="")  # Empty space # Blue block
            elif column == "1":
                if devMode:
                    print("\U0001F7E9", end="")  # Show ships in dev mode # Green block
                else:
                    print("\U0001F7E6", end="")  # Hide ships # Blue block
            elif column == "2":
                print("\U0001F7E5", end="")  # Hit # Red block
            elif column == "3":
                print("\U00002B1C", end="")  # Miss # White block
            elif column == "4":
                if devMode:
                    print("\U0001F7EB", end="")  # Show islands # brown block 
                else:
                    print("\U0001F7E6", end="")  # Hide ships # Blue block
            elif column == "5":
                print("\U0001F7E7", end="") # Hit islands # Orange block
        print()

#Keep track of ships not sunken
def printShips(fleet):
    shipsAlive = 0
    for i in fleet:
        if i[1]:
            shipsAlive += 1
    print(f"ships afloat: {shipsAlive}")

#Keeps track of score
def printPoints(score): 
    print(f"Score: {score}")

#Clear screen
def cls():
    print("\033[H\033[2J\033[3J", end="", flush=True)

#Removes previous line
def rmLine(): 
    print("\033[1A\033[2K", end="")

# ------------------ Creating Board End ------------------

# ------------------ StartIntro User Input ---------------
def _enable_windows_ansi():
    """Enable ANSI escape codes on Windows CMD/PowerShell if supported."""
    if os.name != "nt":
        return
    try:
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
        mode = ctypes.c_ulong()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            # ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004
            kernel32.SetConsoleMode(handle, mode.value | 0x0004)
    except Exception:
        pass

def _is_interactive_tty():
    """Return True only when stdin and stdout are attached to a real terminal."""
    try:
        return sys.stdin.isatty() and sys.stdout.isatty()
    except Exception:
        return False

def _read_key_windows():
    """Read a single key or arrow escape sequence on Windows."""
    ch = msvcrt.getch()

    # Legacy Windows console scan codes (\x00 or \xe0 + H/P)
    if ch in (b"\x00", b"\xe0"):
        ch2 = msvcrt.getch()
        if ch2 == b"H":
            return "UP"
        if ch2 == b"P":
            return "DOWN"
        return ""

    # ANSI escape sequences used by Windows Terminal and VS Code ConPTY
    if ch == b"\x1b":
        time.sleep(0.01)
        if msvcrt.kbhit() and msvcrt.getch() in (b"[", b"O"):
            time.sleep(0.01)
            if msvcrt.kbhit():
                code = msvcrt.getch()
                if code == b"A":
                    return "UP"
                if code == b"B":
                    return "DOWN"
        return ""

    if ch in (b"w", b"W", b"k", b"K"):
        return "UP"
    if ch in (b"s", b"S", b"j", b"J"):
        return "DOWN"
    if ch in (b"\r", b"\n"):
        return "ENTER"
    if ch == b"\x03":
        raise KeyboardInterrupt
    return ""

def _read_key_posix():
    """Read a single key or arrow escape sequence on macOS and Linux."""
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        # Unbuffered read captures multi-byte sequences (\x1b[A, \x1bOA) intact
        data = os.read(fd, 8)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

    if data.startswith((b"\x1b[", b"\x1bO")):
        if data.endswith(b"A"):
            return "UP"
        if data.endswith(b"B"):
            return "DOWN"
        return ""

    if data in (b"w", b"W", b"k", b"K"):
        return "UP"
    if data in (b"s", b"S", b"j", b"J"):
        return "DOWN"
    if data in (b"\r", b"\n"):
        return "ENTER"
    return ""

def _fallback_select(options, prompt):
    """Numbered input() fallback for IDLE, Git Bash pipes, or non-TTY panes."""
    print(prompt)
    for i, option in enumerate(options, start=1):
        print(f"  {i}. {option}")

    while True:
        raw = input(f"Enter choice (1-{len(options)}): ").strip()
        if raw.isdigit():
            idx = int(raw) - 1
            if 0 <= idx < len(options):
                return options[idx]
        print(f"Please enter a number between 1 and {len(options)}.")

def select_option(options, prompt="Use ↑/↓ (or W/S) and press Enter:"):
    """Display an interactive terminal selector with cross-platform fallbacks."""
    if not options:
        raise ValueError("options must contain at least one item")

    if not _is_interactive_tty():
        return _fallback_select(options, prompt)

    _enable_windows_ansi()
    read_key = _read_key_windows if os.name == "nt" else _read_key_posix
    selected = 0

    print(prompt)
    print("\033[?25l", end="", flush=True)  # Hide cursor
    try:
        while True:
            for i, option in enumerate(options):
                if i == selected:
                    print(f"\033[2K  \033[1;36m>\033[0m \033[7m {option} \033[0m")
                else:
                    print(f"\033[2K    {option}")

            key = read_key()
            if key == "UP":
                selected = (selected - 1) % len(options)
            elif key == "DOWN":
                selected = (selected + 1) % len(options)
            elif key == "ENTER":
                return options[selected]

            print(f"\033[{len(options)}A\r", end="", flush=True)
    except (OSError, Exception) as exc:
        if isinstance(exc, KeyboardInterrupt):
            raise
        # Restore cursor and fall back cleanly if terminal refuses raw mode
        print("\033[?25h", end="", flush=True)
        return _fallback_select(options, prompt)
    finally:
        print("\033[?25h", end="", flush=True)  # Always restore cursor

# ---------------- End Intro User Input -------------------


#All in one deal
if __name__ == "__main__":
    main()

# Last edit: 11/27/2026 1:23 PM
