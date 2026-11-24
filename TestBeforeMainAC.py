import random, time  # Set board and time
import hashlib  # hashing for password
import sys  # Used for system exit


# ------------------ Main Start ------------------

def main():
    runner = True
    devMode = False
    runner, devMode = introScreen()

    while runner:
        cls()
        gameBoard, fleet = setRandomShips(newBoard(), devMode) 
        printBoard(gameBoard, devMode)
        printShips(fleet)
        upos, exitCheck = getUserPosition()

        while not checkBoard(gameBoard, exitCheck):
            for i in upos:
                if str(i).isalpha():
                    bposx = ord(i) - 65
                elif str(i).isdigit():
                    bposy = int(i) - 1
            hitShip(gameBoard, bposx, bposy, fleet)
            time.sleep(1)
            cls()
            printBoard(gameBoard, devMode)
            if checkBoard(gameBoard, exitCheck):
                break
            printShips(fleet)
            upos, exitCheck = getUserPosition()
        cls()
        if exitCheck != -1:
            print("You Sunk All The Ships!")
            celebration()
            time.sleep(3)
            cls()
            print("Thanks for playing!")
            time.sleep(2)
        else:
            exitingLine()
        runner, devMode = introScreen()


def celebration():
    banner = r"""
    ██╗   ██╗██╗ ██████╗████████╗ ██████╗ ██████╗ ██╗   ██╗██╗
    ██║   ██║██║██╔════╝╚══██╔══╝██╔═══██╗██╔══██╗╚██╗ ██╔╝██║
    ██║   ██║██║██║        ██║   ██║   ██║██████╔╝ ╚████╔╝ ██║
    ╚██╗ ██╔╝██║██║        ██║   ██║   ██║██╔══██╗  ╚██╔╝  ╚═╝
     ╚████╔╝ ██║╚██████╗   ██║   ╚██████╔╝██║  ██║   ██║   ██╗
      ╚═══╝  ╚═╝ ╚═════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚═╝
    """
    print(banner)


# ------------------ Main End ------------------

# ------------------ Determine Hit/User Decision Start ------------------

def getUserPosition():
    # Takes a user input, checks if it is valid, and returns the full user value as a string,
    # just the X position on the board, and the Y position on the board.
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

    return posList, exitCheck


def splitLetterNumber(value: str):
    # Splits a string value given to it into letters and numbers
    # and returns the values as a list.
    # If there isnt any letters present, then it will return X as a placeholder value.

    letters = "".join(ch for ch in value if ch.isalpha())
    numbers = "".join(ch for ch in value if ch.isdigit())

    if not letters or letters > "J":
        letters = "X"
    else:
        letters = letters

    numbers = int(numbers) if numbers else 99

    return [letters, int(numbers)]

def hitShip(board, bposx, bposy, fleet):
    # Takes the board and the position of the hit as input,
    # and updates the board whether the hit was successful or not.
    # If the position has already been hit or missed, it prints the user accordingly.
    global score
    if board[bposy][bposx] == "1": 
        print("Hit!")
        board[bposy][bposx] = "2"  # Mark as hit
        score += 100
        shipManager(board, fleet, bposx, bposy)
    elif board[bposy][bposx] == "2":
        print("You already hit this position. Try again.")
    elif board[bposy][bposx] == "3":
        print("You already missed this position. Try again.")
    else:
        print("Miss!")
        board[bposy][bposx] = "3"  # Mark as miss

def checkBoard(board, checkVar):
    # Checks the entire board and returns True
    # if all ships have been sunk (i.e., no "1" remains on the board),
    # or if the user has chosen to quit the game (checkVar == "-1").

    if checkVar == -1:
        return True
    for row in board:
        for cell in row:
            if cell == "1":
                return False
    return True

def shipManager(board, fleet, bposx, bposy):
    global score # BIG POOP
    if board[bposy][bposx] == "2":
        for ship in fleet:
            for l in range(2, len(ship), 2):
                if ship[l] == bposx and ship[l + 1] == bposy:
                    ship[l] = -1
                    ship[l + 1] = -1
                    alive = ship[1]
                    sunk = True
                    for pos in range(2, len(ship), 2):
                        if ship[pos] != -1 or ship[pos + 1] != -1:
                            sunk = False
                            break
                    ship[1] = not sunk
                    if alive and not ship[1]:
                        print("You sunk a ship!") 
                        score += ship[0] * 100 # BIG POOP
                        time.sleep(1)
                    return fleet
    return fleet


# ------------------ Determine Hit/User Decision End ------------------

# ------------------ Main Screen (User Inputs) Start ------------------
def introScreen():
    # Guides user into chosing what mode to play the game in,
    # and returns two booleans to determine if the game should continue running or not
    # and whether to run it on developer mode.

    cls()
    check = 0

    while check != 2:
        check = int(input("Welcome to Battleship the game! \n\n1 - New Game"
                          "\n2 - Exit\n3 - Instructions\n4 - Developer Mode\nEnter: ").strip())
        if check == 1:
            return startGame()
        elif check == 2:
            exit()
        elif check == 3:
            instructionScreen()
        elif check == 4:
            return developerMode()
        else:
            print("Enter valid number.")


# start new game
def startGame():
    cls()
    loadingGame()
    print()
    return True, False


# exit
def exit():
    cls()
    exitingGame()
    time.sleep(1)
    sys.exit()

# instructions
def instructionScreen():
    global devMode
    devMode = False
    cls()
    loadingInstruction()
    cls()
    print("-------- Instructions for Battleship --------")
    print()
    print("- Try to sink all enemy ships.")
    print("- Enter coordinates to attack (e.g., A5).")
    print("- '\U0001F7E6' represents empty fields, '\U0001F7E5' represents a hit, '\U00002B1C' represents a miss.")
    print()
    print("-------- Instructions for Battleship --------")
    time.sleep(2)
    print()
    return True, devMode

# dev mode
def developerMode():
    attempt = 0
    devMode = False
    cls()
    password = input("Please enter your password: ")
    while attempt < 2:
        if hashPassword(password) == PASSWORD_HASH:
            cls()
            print("Developer Mode activated. Ships will be visible on the board as '\U0001F7E9'.")
            devMode = True
            loadingDevMode()
            #attempt += 1
            return True, devMode
        elif password != PASSWORD_HASH:
            cls()
            attempt += 1 
            print("Invalid password. Please try again.")
            password = input("Please enter your password: ")
            
    cls()
    print("Too many failed attempts. ", end="")
    exitingGame()
    rmLine()
    return False, devMode

# Password hash for "password"
PASSWORD_HASH = "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8"

# Password hashing algorithm for developer password
def hashPassword(text):  # parameters: str  returns: str (hex digest)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

# ------------------ Main Screen (User Inputs) End ------------------

# ------------------ Loading Screen Start ------------------

def loadingDevMode(): # Will be changed to sandbox when doing that
    print(f'Loading Developer Environment', end='', flush=True)
    for i in range(3):
        print('.', end='',flush=True)
        time.sleep(.7)
    print()
    rmLine()
    print('Developer Environment Loaded Successfully!')
    time.sleep(.7)

def loadingGame(): # Qol: swapped print() statement with rmLine() 
    print(f'Loading Game', end='', flush=True)
    for i in range(3):
        print('.', end='',flush=True)
        time.sleep(.7)
    print()
    rmLine()
    print('Game Loaded Successfully!')
    time.sleep(.7)

def exitingGame(): # Qol: swapped print() statement with rmLine() 
    print(f'Exiting', end='', flush=True)
    for i in range(3):
        print('.', end='', flush=True)
        time.sleep(.5)
    print()
    rmLine()
    print('Thanks For Playing!')
    # time.sleep(1) moved to function exit() for universalizing this function

def loadingInstruction(): # Qol: swapped print() statement with rmLine() 
    print(f'Loading Instructions', end='', flush=True)
    for i in range(3):
        print('.', end='', flush=True)
        time.sleep(.5)
    print()
    rmLine()
    print('Instructions Loaded Successfully!')
    time.sleep(.5)
    print()

def exitingLine(): 
    print(f'Exiting', end='', flush=True)
    for i in range(3):
        print('.', end='', flush=True)
        time.sleep(.5)
    print()
    rmLine()

# ------------------ Loading Screen End ------------------

# ------------------ Creating Board Start ------------------
def newBoard():
    # Generates a new 10x10 board with all positions initialized to the integer 0 (empty).

    board = []

    for i in range(10):
        row = []
        for j in range(10):
            row.append("0")
        board.append(row)

    return board


def setRandomShips(board, devMode):
    # Places ships of varying sizes (editable) randomly on the board without overlapping,
    # and returns the updated board.
    # Follow the steps outlined in the comments below to
    # edit number of ships and their sizes.

    # Each ship list within fleet will contain all its positions in the order of:
    # position x, position y, position 2 x, position 2 y, ... position n x, position n y.
    # The first position (the value at position 0) will always be the size of the ship
    # The second position (The value at position 1) will always be its status (True for alive, False for sunk) 

    # Default values for ships and sizes

    ship1 = [2, True]
    ship2 = [2, True]
    ship3 = [3, True]
    ship4 = [4, True]
    ship5 = [5, True]

    if devMode:
        temp = True
        while temp:
            checkCustom = input("Do you want to choose your own ships or use default ships? (yes/no): ")
            rmLine()
            if checkCustom.strip().lower() == "yes":
                fleet = fleetMaker() # devMode (sandbox) custom fleet
                temp = False
            elif checkCustom.strip().lower() == "no":
                fleet = [ship1, ship2, ship3, ship4, ship5]  # Default fleet
                temp = False
            else:
                print("Invalid option. ", end="")
    else:
        fleet = [ship1, ship2, ship3, ship4, ship5]  # Default fleet

    for ship in fleet:
        placed = False
        while not placed:
            posx = random.randint(0, 9)
            posy = random.randint(0, 9)
            direction = random.choice(['up', 'down', 'left', 'right'])
            if canPlaceShip(board, posx, posy, ship[0], direction):
                placeShip(board, posx, posy, ship, direction)
                placed = True
    return board, fleet

def fleetMaker():
    fleet = []
    check = True
    while check:
        shipCount = int(input("How many ships do you want? (min - 1 max - 6): "))
        if shipCount <= 6 and shipCount >= 1:
            check = False
        else:
            rmLine()
            print("Enter a valid value. ", end="")
    for i in range(shipCount):
        check = True
        while check:
            shipSize = int(input(f"Please enter size of the ship {i+1} (min - 2 max - 5): "))
            if shipSize <= 5 and shipSize >= 2:
                fleet.append([shipSize, True])
                check = False
            else:
                rmLine()
                print("Enter a valid value. ", end="")
    cls() # clears screen to remove prompts of ships
    return fleet

def canPlaceShip(board, posx, posy, ship, direction):
    # Takes the board, position, ship size, and direction as input
    # and returns True if the ship can be placed at the specified position
    # and direction without going out of bounds or overlapping with existing ships.
    # Otherwise, it returns False.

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


def placeShip(board, posx, posy, ship, direction):
    # Places a ship on the board at the specified position and direction.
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


def printBoard(gameBoard, devMode):
    # Prints the current state of the game board to the console.
    # If devMode is True, ships will be visible on the board as "T".
    # Otherwise, ships will be hidden and represented as "O".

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
            else:
                print("\U00002B1B", end="")  # Unknown state (assume empty) # Black block
        print()

score = 0 # BIG POOP
def printShips(fleet):
    global score # BIG POOP
    shipsAlive = 0
    for i in fleet:
        if i[1]:
            shipsAlive += 1
    print("ships afloat:", shipsAlive)
    print(f'Score: {score}') # BIG POOP

def cls():
    # Clears screen.
    print("\033[H\033[2J\033[3J", end="", flush=True)

def rmLine(): # Qol: Changed rmLoading() into rmLine() as it does the same thing plus using it at other parts
    # Uses ANSI escape codes to erase the line above and move the cursor up.  
    print("\033[1A\033[2K", end="")

# ------------------ Creating Board End ------------------

# edit so the game prints out when you sink a full ship,
# not just when you sink all the ships.

if __name__ == "__main__":
    main()


# Last edit: 11/23/2026 3:13 AM
