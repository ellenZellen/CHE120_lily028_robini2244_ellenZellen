#Coded by LY
import random
#random is needed to generate random numbers to create the ocean wave pattern, and decide where the treasure chests are hidden on the board.
import sys
#sys is needed for the exit() function, which stops any code in the line after it from running, stopping the program.
import math
#math is needed for the sprt() function, which is used when finding the closest treasure chest.
import time
#time is needed to run the time.time() function for the timer

def getNewBoard():
    # Create a new 60x15 board data structure.

    choice = input ("Would you like to choose a map or have the map be randomly generated? Please input Choose/Random: ").lower()
   #if the users input is not choose or random, the map will not be generated and they will recieve the response below. 
    while choice not in ("choose", "random"):
        choice = input ("Not a valid input. Please input one of Choose/Random: ").lower()

    #if the player would like to choose the map, they will be given the map options and asked to pick one
    if choice == "choose":
        board_choice = input ("Which map would you like? Please input Ocean/Forest/Sky: ").lower()

    #if the players input is not one of the map choices, the map will not be generated and they will recieve the response below. 
        while board_choice not in ("ocean","forest","sky"):
            board_choice = input ("Not a valid input. Please input one of Ocean/Forest/Sky: ").lower()
            
    #if the player would like the map to be randomized, the code will choose an option out of ocean, forest, or sky. 
    elif choice == "random":
        board_choice = random.choice(["ocean","forest","sky"])


    # Three different characters are used for each map to make it more distinct and readable.

    #Defines the characters that will make up the map for if the map chosen is ocean
    if board_choice == "ocean":
        char1 = "𓂁"
        char2 = "~" 
        char3= "-"

    #Defines the characters that will make up the map for if the map chosen is forest
    elif board_choice == "forest":
        char1 = "↟" 
        char2 = "."  
        char3 = "_"

    #Defines the characters that will make up the map for if the map chosen is sky. 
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
            
    #Randomly choose one out of the three of the previously defined characters to make a unique board
            
            #If the return value of random.randint is 0, character 1 will be used
            randomize = random.randint(0,2)
            if randomize == 0:
                board[x].append(char1)
            #If the return value of random.randint is 1, character 2 will be used
            elif randomize == 1:
                board[x].append(char2)
            #if the return value of random.randint is 2, character 3 will be used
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

#Coded by LY
def showInstructions():
    print('''Instructions:

You are a treasure hunter. Your current mission is to use radar devices to find three 
treasure chests within 8 minutes. But you only have 20 cheap radars that display distance, 
not direction. 

Thanks to your maps, you know that there are treasure chests hidden in the ocean,
forest, and sky. It is up to you to choose which map you want to use. 

Enter the coordinates to drop a radar device. The map will be marked with how far away 
the nearest chest is, or an X if it is beyond the radar device's range. For example, 
the C marks are where chests are. The radar device shows a 3 because the closest chest
is 3 spaces away.

1 2 3
012345678901234567890123456789012

 0 --𓂁-~𓂁𓂁~~-𓂁-~𓂁~𓂁𓂁𓂁𓂁~-~~-~-𓂁~𓂁-𓂁- 0
 1 ~𓂁𓂁-𓂁-𓂁--𓂁-𓂁-𓂁~𓂁~-𓂁-~~-~~-~-𓂁𓂁~- 1
 2 -𓂁~C~-3~𓂁~-~𓂁C~~-𓂁--𓂁---~~-~~-𓂁𓂁 2
 3 -𓂁~~-~~𓂁~𓂁~-~~-~~~~~𓂁-~-𓂁-~𓂁~--- 3
 4 ~~--𓂁𓂁~𓂁𓂁~-𓂁𓂁C𓂁-𓂁𓂁𓂁-~~𓂁-𓂁𓂁~~-~𓂁𓂁 4

012345678901234567890123456789012
1 2 3
(In the real game, the chests are not visible in the ocean.)

Press enter to continue...''')
#pause program execution using input() without storing the return value in order to prevent the second half of the instructions from scrolling past too quickly.
#so basically it gives the player time to read the first screen.
    input()
#prints the second part of the instructions explaining what happens when a chest is found 
#other radar readings update to point to the closest chest and the max radar range (9 spaces)
    print('''When you drop a radar device directly on a chest, you retrieve it and the other
radar devices update to show how far away the next nearest chest is. The chests
are beyond the range of the radar device on the left, so it shows an X.

1 2 3
012345678901234567890123456789012

 0 --𓂁-~𓂁𓂁~~-𓂁-~𓂁~𓂁𓂁𓂁𓂁~-~~-~-𓂁~𓂁-𓂁- 0
 1 ~𓂁𓂁-𓂁-𓂁--𓂁-𓂁-𓂁~𓂁~-𓂁-~~-~~-~-𓂁𓂁~- 1
 2 -𓂁~X~-7~𓂁~-~𓂁C~~-𓂁--𓂁---~~-~~-𓂁𓂁 2
 3 -𓂁~~-~~𓂁~𓂁~-~~-~~~~~𓂁-~-𓂁-~𓂁~--- 3
 4 ~~--𓂁𓂁~𓂁𓂁~-𓂁𓂁C𓂁-𓂁𓂁𓂁-~~𓂁-𓂁𓂁~~-~𓂁𓂁 4

012345678901234567890123456789012
1 2 3

However, you have to be careful. There are also trashcans hidden in the ocean, forest, and sky 
around the treasure chests. If you drop a radar on a trashcan, you must solve a math problem to
continue. Hopefully you remember your derivatives and vectors! If you answer incorrectly, you will
be given a hint. **(maybe you lose a radar if you answer incorrectly?)!! ASK TEAM. Be sure to solve
the math probelms quickly, because the clock keeps ticking down while you are solving the problems.

The treasure chests and trash cans don't move around. Radar devices can detect treasure chests
up to a distance of 9 spaces. Try to collect all 3 chests before running out of radar devices or time. 

Good luck!

Press enter to continue...''')
#here pause again so the player can finish reading before the actual game board is drawn
    input()

TOTAL_TIME = 48
#The time function is the amount of time since the Unix epoch
start_time = time.time()

input("When your ready to begin, press ENTER")

while True:
    #The elaspsed time is the difference between the current and start time
    elapsed_time = time.time() - start_time
    #The amount of time a player has left is the difference between the total time and how much has passed already
    remaining_time = TOTAL_TIME - elapsed_time

    #If the time remaining reaches zero print the game over message
    if remaining_time <= 0:
        print("\nOut of Time :( Game Over.")
        #Break ends the loop
        break
        #The exit function will terminate the program
        sys.exit()
    #The f string adds the values inside of a string
    #The carriage return function moves the cursor to the beginning of the current line so each print statement overwrites the previous text.
    #Use integer function so the secconds display as a whole integer
    #The end function prevents the print function from adding a line at the end so the cursor stays in the same spot
    #The flush function will force Python to push text to the screen every time the print function runs
    print(f"\rTime remaining: {int(remaining_time)}s   ", end="", flush=True)

# Coded by EZ
def getRandomTrashcans(chests):
    # Generate 15 trash cans in total, ensuring 5 are placed around each treasure chest within the radar's range (max distance of 9)
    trashcans = []
    
    # Loop through each treasure chest coordinate to generate its surrounding trash cans
    for cx, cy in chests:
        generatedCount = 0
        while generatedCount < 5:
            # Pick a random offset within the 9-unit radar range
            offsetX = random.randint(-9, 9)
            offsetY = random.randint(-9, 9)
            
            # Calculate the actual coordinates of the trash can on the board
            tx = cx + offsetX
            ty = cy + offsetY
            
            # Calculate the exact distance from the chest to ensure it is within 9 units and not overlapping the chest itself
            distance = math.sqrt(offsetX**2 + offsetY**2)
            
            # Check if the coordinates are valid, within board boundaries, and not duplicate
            if 0 <= tx <= 59 and 0 <= ty <= 14 and 0 < distance <= 9:
                if [tx, ty] not in trashcans and [tx, ty] not in chests:
                    trashcans.append([tx, ty])
                    generatedCount += 1
                    
    return trashcans
