import numpy as np

input = np.genfromtxt("input.txt", dtype = str, delimiter=1)

print((input.shape))

# Can give transposed array to find out vertical matches as well
def horizontal(inputArray):
    rowIndex = 0
    colIndex = 0
    finds = 0
    
    nRows, nCols = inputArray.shape
    
    while rowIndex <= nRows - 1:
        while colIndex <= nCols - 1:
            chars = inputArray[rowIndex][colIndex:colIndex+4]
            combined = ''.join(chars)
            
            if combined == "XMAS" or combined == "SAMX":
                finds += 1
            
            colIndex += 1
        rowIndex += 1
        colIndex = 0
    
    return finds

# This is for diagonals going from bottom left to top right
def diag1(inputArray):
    nRows, nCols = inputArray.shape
    finds = 0
    
    # Check all possible starting pos for diags
    for startRow in range(nRows):
        for startCol in range(nCols):
            # Build stsring
            diagonal = ""
            x, y = startRow, startCol
            
            for _ in range(4):
                if x < nRows and y < nCols:
                    diagonal += inputArray[x, y]
                    
                    x += 1
                    y += 1
                else:
                    break
            
            # Check string
            if diagonal == "XMAS" or diagonal == "SAMX":
                finds += 1
    
    return finds

# This is for top left to bottom right, similar to above fn
def diag2(inputArray):
    nRows, nCols = inputArray.shape
    finds = 0
    
    for start_row in range(nRows):
        for start_col in range(nCols):
            diagonal = ""
            x, y = start_row, start_col
            
            for _ in range(4):
                if x < nRows and y >= 0:
                    diagonal += inputArray[x, y]
                    x += 1
                    y -= 1
                else:
                    break
            
            if diagonal == "XMAS" or diagonal == "SAMX":
                finds += 1
    
    return finds


result1 = horizontal(input) + horizontal(np.transpose(input)) + diag1(input) + diag2(input)

print(f"part 1 result = {result1}")

# ------
# Part 2
#-------

def MASSearch(inputArray):
    nRows, nCols = inputArray.shape
    finds = 0
    
    for start_row in range(nRows):
        for start_col in range(nCols):
            if start_col + 2 < nCols and start_row + 2 < nRows :
                top_left = inputArray[start_row, start_col]
                top_right = inputArray[start_row, start_col + 2]
                center = inputArray[start_row + 1, start_col + 1]
                bot_left = inputArray[start_row + 2, start_col]
                bot_right = inputArray[start_row + 2, start_col + 2]
                
                # For all possible patterns, center == A
                if center == "A":
                    # Check for each pattern
                    pattern1 = (top_left == "M" and top_right == "S" and bot_left == "M" and bot_right == "S")
                    pattern2 = (top_left == "M" and top_right == "M" and bot_left == "S" and bot_right == "S")
                    pattern3 = (top_left == "S" and top_right == "M" and bot_left == "S" and bot_right == "M")
                    pattern4 = (top_left == "S" and top_right == "S" and bot_left == "M" and bot_right == "M")
                    
                    if pattern1 or pattern2 or pattern3 or pattern4:
                        finds += 1  
    
    return finds

print(f"Part 2 result = {MASSearch(input)}")