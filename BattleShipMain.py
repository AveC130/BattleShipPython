import random, time
import hashlib


PASSWORD_HASH = "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8"

def hashPassword(text): #parameters: str  returns: str (hex digest)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def main():
    COLUMN_LABELS = "ABCDEFGHIJ"
    runner = True
    devMode = False
    runner, devMode = introScreen()

    while runner:
        cls()
        gameBoard = setRandomShips(newBoard())
        printBoard(gameBoard, devMode)
        pos = input("Enter position to hit (e.g. A5, -1 to quit): ").strip().upper()
        print(pos)
        if pos != "-1":
            posList = list(pos)
            if posList[0] != "-1":
                posx = COLUMN_LABELS.index(posList[0])
                posy = int(posList[1]) -1
            else:
                posx = "-1"
        else:
            posx = "-1"

        while not checkBoard(gameBoard, posx):
            for i in pos:
                if i.isalpha():
                    posx = ord(i) - 65
                elif i.isdigit():
                    posy = int(i) - 1
            hitShip(gameBoard, posx, posy)
            time.sleep(2)
            cls()
            printBoard(gameBoard, devMode)
            if checkBoard(gameBoard, posx):
                break
            pos = input("Enter position to hit (e.g. A5, -1 to quit): ").strip().upper()
            if pos != "-1":
                posList = list(pos)
                if posList[0] != "-1":
                    posx = COLUMN_LABELS.index(posList[0])
                    posy = int(posList[1]) -1
                else:
                    posx = "-1"
            else:
                posx = "-1"
        cls()
        if posx != "-1":
            print("You sunk all the ships! Congratulations!")
            time.sleep(2)
            print("Thanks for playing!")
            time.sleep(3)
        else:
            print("Thanks for playing!")
            time.sleep(2)
        runner, devMode = introScreen()

def introScreen(): #parameters: none  returns: boolean
    cls()
    check = 0
    devMode = False
    while check!=2:
        check = int(input("Welcome to Battleship the game! \n\n1 - start new game\n2 - exit\n3 - instructions\n4 - dev mode\nEnter: ").strip())
        if check == 1:
            time.sleep(0.5)
            cls()
            gameBoard = setRandomShips(newBoard())
            printBoard(gameBoard, devMode)
            return True, devMode
        elif check == 2:
            cls()
            print("Thanks for playing!")
            return False, devMode
        elif check == 3:
            cls()
            print("Instructions for Battleship:")
            print("- Try to sink all enemy ships.")
            print("- Enter coordinates to attack (e.g., A5).")
            print("- 'O' represents empty fields, 'X' represents a hit, '#' represents a miss.")
            return True, devMode
        elif check == 4:
            attempt = 3
            password = input("Please enter your password: ").strip().lower()
            while attempt > 0:
                if hashPassword(password) == PASSWORD_HASH:
                    cls()
                    print("Developer Mode activated. Ships will be visible on the board as \"T\".")
                    devMode = True
                    time.sleep(3)
                    attempt -= 1
                    return True, devMode
                elif password != PASSWORD_HASH:
                    cls()
                    print("Invalid password. Please try again.")
                    password = input("Please enter your password: ").strip()
                    attempt += 1

        else:
            print("Enter valid number.")

def newBoard(): #parameters: none  returns: 10x10 table
    board = []

    for i in range(10):
        row = []
        for j in range(10):
            row.append("0")
        board.append(row)

    return board

def setRandomShips(board): #parameters: table  returns: table

    # Define number of ships and ship sizes

    ship1 = 2
    ship2 = 2
    ship3 = 3
    ship4 = 4
    ship5 = 5
    # NOTICE: Input ship variable in the list "fleet" below to add more ships to the game
    fleet = [ship1, ship2, ship3, ship4, ship5]

    for ship in fleet:
        placed = False
        while not placed:
            posx = random.randint(0, 9)
            posy = random.randint(0, 9)
            direction = random.choice(['up', 'down', 'left', 'right'])
            if canPlaceShip(board, posx, posy, ship, direction):
                placeShip(board, posx, posy, ship, direction)
                placed = True

    return board

def canPlaceShip(board, posx, posy, ship, direction): #parameters: table, posx, posy, ship, direction  returns: boolean
    # Check if the ship can be placed in the specified direction without going out of bounds or overlapping with existing ships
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

def placeShip(board, posx, posy, ship, direction): #parameters: table, posx, posy, ship, direction  returns: none
    if direction == 'up':
        for i in range(ship):
            board[posy - i][posx] = "1"
    elif direction == 'down':
        for i in range(ship):
            board[posy + i][posx] = "1"
    elif direction == 'left':
        for i in range(ship):
            board[posy][posx - i] = "1"
    elif direction == 'right':
        for i in range(ship):
            board[posy][posx + i] = "1"

def hitShip(board, posx, posy): #parameters: table, posx, posy  returns: none
    if board[posy][posx] == "1":
        print("Hit!")
        board[posy][posx] = "2"  # Mark as hit
    elif board[posy][posx] == "2":
        print("You already hit this position. Try again.")
    elif board[posy][posx] == "3":
        print("You already missed this position. Try again.")
    else:
        print("Miss!")
        board[posy][posx] = "3"  # Mark as miss 

def checkBoard(board, checkVar): #parameters: table, str returns: boolean
    if checkVar == "-1":
        return True
    for row in board:
        for cell in row:
            if cell == "1":
                return False
    return True

def printBoard(gameBoard, devMode): #parameter: table, boolean  returns: none (prints formatted gameboard)
    COLUMN_LABELS = "ABCDEFGHIJ"
    ROW_LABELS = range(1, 11)
    print("     " + " ".join(COLUMN_LABELS), end="  \n")
    print("--------------------------")

    for row_label, row in zip(ROW_LABELS, gameBoard):
        print(f"{row_label:2} | ", end="")
        for column in row:
            if column == "0": 
                print("O", end=" ")  # Empty space
            elif column == "1":
                if devMode:
                    print("T", end=" ")  # Show ships in dev mode
                else:
                    print("O", end=" ")  # Hide ships
            elif column == "2":
                print("X", end=" ")  # Hit 
            elif column == "3":
                print("#", end=" ")  # Miss
            else:
                print("x", end=" ")  # Unknown state (assume empty)
        print()

def cls(): #clears screen
    print("\033[H\033[2J\033[3J", end="", flush=True)

# edit so the game prints out when you sink a full ship, not just when you sink all the ships.

if __name__ == "__main__":
    main()

"""


step 1: select random position on the table (random.randint)
step 2: figure out where free spaces are at one by one (up, down, left, right)
step 3: out of all choices (up, down, left, right) that are free, select one at random (random.randint)
step 4: place ship in that position (0 gets turned into 1)
step 5: repeat steps 1-4 for each ship (ship1, ship2, ship3)



"""

# Last edit: 11/19/2024 1:13 PM
