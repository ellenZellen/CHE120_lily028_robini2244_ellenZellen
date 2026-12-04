import random
#random is needed to generate random numbers to create the ocean wave pattern, and decide where the treasure chests are hidden on the board.
import sys
#sys is needed for the exit() function, which stops any code in the line after it from running, stopping the program.
import math
#math is needed for the sprt() function, which is used when finding the closest treasure chest.

def getNewBoard():
    # Create a new 60x15 board data structure.

    choice = input ("Would you like to choose a map or have the map be randomly generated? Please input Choose/Random: ").lower()
    while choice not in ("choose", "random"):
        choice = input ("Not a valid input. Please input one of Choose/Random: ").lower()

    if choice == "choose":
        board_choice = input ("Which map would you like? Please input Ocean/Forest/Sky: ").lower()

        while board_choice not in ("ocean","forest","sky"):
            board_choice = input ("Not a valid input. Please input one of Ocean/Forest/Sky: ").lower()
    elif choice == "random":
        board_choice = random.choice(["ocean","forest","sky"])


    if board_choice == "ocean":
        char1 = "𓂁"
        char2 = "~" 
        char3= "-"

    elif board_choice == "forest":
        char1 = "↟" 
        char2 = "."  
        char3 = "_"

    else:
        char1 = "⋆"  
        char2 = "^" 
        char3 = "'"
    
    board = []
    #The list below represents the x coordinates
    #To get the first list to contain 60 lists, this for loop will add 60 blank lists to the board    
    for x in range(60): # The main list is a list of 60 lists.
        board.append([])
        #This for loop is used to add 15 single-character strings       
        for y in range(15): # Each list in the main list has 15 single-character strings.
    # Use different characters for the ocean to make it more readable.
    #Randomly choose one of the following characters to make a unique board
            #If the return value of random.randint is 0, ~ will be used

            randomize = random.randint(0,2)
            if randomize == 0:
                board[x].append(char1)
            #If the return value of random.randint is not 0, ` will be used
            elif randomize == 1:
                board[x].append(char2)
            else: 
                board[x].append(char3)
            
    #Returns the value in board            
    return board

# drawBoard will be called on to draw the actual board
def drawBoard(board):
    # Draw the board data structure.
    #This string will be the first row of the board
    #Creates a string with the numbers 
    tensDigitsLine = '    ' # Initial space for the numbers down the left side of the board
    #Loops variable i through numbers 1-5 and adds 9 spaces between them
    for i in range(1, 6):
        tensDigitsLine += (' ' * 9) + str(i)

    # Print the numbers across the top of the board.
    #Prints string assigned to tensDigitsLine
    print(tensDigitsLine)
    #Prints three spaces so that the row lines up correctly, and prints the string 0123456789 six times

    print('   ' + ('0123456789' * 6))
    print()

    # Print each of the 15 rows (0-14)
    for row in range(15):
        # Single-digit numbers need to be padded with an extra space so that the board lines up correctly
        if row < 10:
            extraSpace = ' '
        else:
            extraSpace = ''

    # Create the string for this row on the board.
        #starts an empty string
        boardRow = ''
        #Moves across the board from left to right
        for column in range(60):
            #Looks up the character stored in each spot as you move across the board  and adds it to the end of the text in boardRow 
            boardRow += board[column][row]
        #then, the string in boardRow is printed with the row numbers defined in row
        print('%s%s %s %s' % (extraSpace, row, boardRow, row))

# Print the x-coordinates across the bottom of the board
    print()
    print('   ' + ('0123456789' * 6))
    print(tensDigitsLine)

#used to test board printing (DELETE!!!!)
if __name__ == "__main__":
    gameBoard = getNewBoard()
    drawBoard(gameBoard)