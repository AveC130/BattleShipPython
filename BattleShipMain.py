import random, time

def main():
    if introScreen():
        gameBoard = newBoard()
        cls()
        printBoard(gameBoard)





def introScreen(): #parameters: none  returns: boolean
    cls()
    check = 0
    while check!=2:
        check = int(input("Welcome to Battleship the game! \n\n1 - start new game\n2 - exit\nEnter: ").strip())
        if check == 1:
            time.sleep(0.5)
            return True
        elif check == 2:
            cls()
            print("Thanks for playing!")
            return False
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
    

    
    return

def checkHit(board, posx, posy): #parameters: table, posx, posy  returns: boolean

    return


def printBoard(gameBoard): #parameter: table  returns: none (prints formatted gameboard)
    for row in gameBoard:
        print("  ".join(row))

def cls(): #clears screen
    print("\033[H\033[2J\033[3J", end="", flush=True)
main()
