import random
import math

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

