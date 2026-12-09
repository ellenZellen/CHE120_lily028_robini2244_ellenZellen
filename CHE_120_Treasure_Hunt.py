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
print('S O N A R !')
print()
print('Would you like to view the instructions? (yes/no)')
#convert the input to lowercase and check if it starts with 'y'(ie. yes, Yes, Y...)
#to make sure user input flexible and prevent accidential skips due to capitalization
if input().lower().startswith('y'):
    showInstructions()
#The isOnBoard function uses the cooridines and the dimentions of the board to determine if they exist on the board.

#annotated by RI
def isOnBoard(x, y):
    # Return True if the coordinates are on the board; otherwise, return False.
    #The and function and Boolean function make sure that both coordinates exist on the board.
    return x >= 0 and x <= 59 and y >= 0 and y <= 14

#The makeMove function will change the board based on the x and y coordinates imputed when making a move.
def makeMove(board, chests, x, y):
    # Change the board data structure with a sonar device character. Remove treasure chests from the chests list as they are found.
    # Return False if this is an invalid move.
    # Otherwise, return the string of the result of this move.
    #Any chest will be closer than 100.
    smallestDistance = 100 
    #Use the Pythagorean theorem and the horizontal distance from the nearest chest, cx-x, and the vertical distance from the nearest chest, cy-y. 
    for cx, cy in chests:
        distance = math.sqrt((cx - x) * (cx - x) + (cy - y) * (cy - y))
        #The loop will find the distance from the sonar device and each chest. The if function will compare each of these distances and assign smallestDistance to the distance from the closest chest. 
        if distance < smallestDistance: # We want the closest treasure chest.
            smallestDistance = distance

    smallestDistance = round(smallestDistance)

    if smallestDistance == 0:
        # xy is directly on a treasure chest!
        #Once a chest if found, use the remove() function to remove its coordinates from the chest data structure.
        chests.remove([x, y])
        #Return message indicating the chest has been found
        return 'You have found a sunken treasure chest!'
    else:
        if smallestDistance < 10:
            #If the distance to the closest chest is less than 10, that coordinate on the board will show up as the string version of that distance
            board[x][y] = str(smallestDistance)
            return 'Treasure detected at a distance of %s from the sonar device.' % (smallestDistance)
        else:
            #If the distance is not less than 10, than the function will show an X on the guessed coordinate on the board
            board[x][y] = 'X'
            return 'Sonar did not detect anything. All treasure chests out of range.'

#The enterPlayerMove function collects the x and y coordinates for the players next move
#prreviousMoves is a parameter that keeps track of the player previous moves that prevents them from entering the same coordinates twice
def enterPlayerMove(previousMoves):
    # Let the player enter their move. Return a two-item list of int xy coordinates.
    print('Where do you want to drop the next sonar device? (0-59 0-14) (or type quit)')
    #The while loop makes sure the sonar device isn't placed in the same spot twice and will ask the player continuously until a unquie coordinate is entered. 
    while True:
        #Define the inputed coordinates as the players move for this round
        move = input()
        #When a player enters quit it will terminate the program with the system exit function
        if move.lower() == 'quit':
            print('Thanks for playing!')
            sys.exit()

        #Using the split function on move makes sure the x and y coordinate are seperate
        move = move.split()
        #Use the length function to ensure that there aren't more than two coordinates given
        #[0] and [1] represent the first and second values in the sequence which are the x then the y value
        #Use the isdigit function make sure that numbers which entered as the coordinates. Both must be true
        #Use the isOnBoard function to make sure the x and y values exist on the board.
        if len(move) == 2 and move[0].isdigit() and move[1].isdigit() and isOnBoard(int(move[0]), int(move[1])):
            #Ensure that the current move does not already exist in the list of previous moves
            if [int(move[0]), int(move[1])] in previousMoves:
                print('You already moved there.')
                continue
            #If this is a unique move that meets the four parameters, a two integer list of the x and y coordinates will be shown
            return [int(move[0]), int(move[1])]
        #If at least one of the four parameters aren't met the while loop will start again and the player will need to enter a new move
        print('Enter a number from 0 to 59, a space, then a number from 0 to 14.')

def getRandomChests(numChests):#This function is to randomly generate the position of the chests on the map
# Create a list of chest data structures (two-item lists of x, y int coordinates).
   #numChests parameter is the number of treasure chests the function should generate
    chests = []
    #The while loop will keep repeating until all the chests have been assigned locations
    while len(chests) < numChests:
        #Two random integers, between 0 and 59 for the x coordinate and between 0 and 14 for the y coordinate are chosen
        #The expression will become a list value
        newChest = [random.randint(0, 59), random.randint(0, 14)]
        if newChest not in chests: # Makes sure a chest is not already in the chosen coordinates
            #modifies the original chest list to add the new chest coordinate
            chests.append(newChest)
    return chests   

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

def handleTrashcanEncounter(trashcans, x, y):
    # Check whether the player's current move [x, y] lands on a hidden trash can
    if [x, y] in trashcans:
        # Remove the triggered trash can so landing on this spot again will not re-trigger it
        trashcans.remove([x, y])
        # Print messages explaining what happened and telling the player to solve a math problem
        print()
        print("Shiver me timbers!! That's a trashcan!")
        print("No treasure for the careless...")
        print("PENALTY!!")
        print("You are now forced to solve a math derivative problem hohohohoho")
        print()

        # Notes!!!!!!! Connect to  math problem function here 
        # eg. askMathQuestion()

        return True
    return False

# Coded by EZ
#main outer game loop: keeps restarting new rounds until the player explicitly choose to quit
while True:
    # Game setup
#reset all variables for a fresh round, give the player 20 turns to find 3 randomly placed chests
    sonarDevices = 20
    #generate a clean 60x15 grid data structure
    theBoard = getNewBoard()
    #generate 3 unique (x,y) coordinates for hidden treasure chests
    theChests = getRandomChests(3)
    # Generate 15 hidden trash cans (5 around each of the 3 chests) for the current round
    theTrashcans = getRandomTrashcans(theChests)

    drawBoard(theBoard)
#render the initial empty board to the console
    previousMoves = []
#initialize an empty list to record all valid (x,y) moves made by the player

#inner turn loop: runs as long as the player still has sonar devices(turns) remaining 
    while sonarDevices > 0:
        # Show sonar device and chest statuses.
#diplay current status so the player knows how many attempts and chests are left
#uses string formatting (%s) to dynamically insert the integer count and list length
        print('You have %s sonar device(s) left. %s treasure chest(s) remaining.' % (sonarDevices, len(theChests)))
#prompt the player for valid (x,y) coordinates that have not been guessed yet
        x, y = enterPlayerMove(previousMoves)
#record the new move in previousMoves because when a chest is found and removed, we must recalculate and update the distance numbers for all previously dropped sonar devices on the board
        previousMoves.append([x, y]) # We must track all moves so that sonar devices can be updated.
#place the sonar on the board, calculate distance to the nearest chest, and get the status message
       
        # Check if the player stepped on a trash can before running normal radar logic
        if handleTrashcanEncounter(theTrashcans, x, y):
            # Redraw the board so the player still sees the current map state
            drawBoard(theBoard)
            continue

        moveResult = makeMove(theBoard, theChests, x, y)
        if moveResult == False:
            continue
        else:
#then check if the player landed directly on a chest which removes that chest from theChests
            if moveResult == 'You have found a sunken treasure chest!':
                # Update all the sonar devices currently on the map.
#rerun makeMove for every past coordinate in previousMoves since one chest was just collected, all exixsting sonar markers on the map are now outdated and must be updated to show distances to the remaining chests
                for x, y in previousMoves:
                    makeMove(theBoard, theChests, x, y)
#redraw the updated map and print the result of the player's lastest move
            drawBoard(theBoard)
            print(moveResult)
#check if all chests have been removed from theChests list. If so, the player wins.
        if len(theChests) == 0:
            print('You have found all the sunken treasure chests! Congratulations and good game!')
#exist the inner turn loop immediately since the game is won
            break
#decrement the remaining sonar device count by 1 after a valid turn
        sonarDevices -= 1

#check if the player landed on a trash can

#loss condition check: if the inner loop ended because sonarDevices reached 0 and not through 'break', let the player know they lost and reveal the coordinates of any undound chests
    if sonarDevices == 0:
        print('We\'ve run out of sonar devices! Now we have to turn the ship around and head')
        print('for home with treasure chests still out there! Game over.')
        print(' The remaining chests were here:')
#loop through the remaining (x,y) pairs in theChests and print their exact locations
        for x, y in theChests:
            print(' %s, %s' % (x, y))

#ask if the player wants to play another round after winning or losing
    print('Do you want to play again? (yes or no)')
#if the response does not start with 'y' or 'Y', terminiate the program.
    if not input().lower().startswith('y'):
        sys.exit()
