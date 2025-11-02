import pandas as pd
import numpy as np

# I use read_fwf and ensure i get 1 col
data = pd.read_fwf('input.txt',header=None,colspecs=[(0, None)])

print(f"data is = {data}, shape = {data.shape}")

safe_count = 0

# Part One
def isSafe(input):
    
    # Single element entries allways pass
    if len(input) < 2:
        return True
    
    diffs = np.diff(input)
    
    # Check if all ascending or descending, using < 0 also eliminates duplicates
    # return false for entries which do not all ascend or descend
    all_ascend = np.all(diffs > 0)
    all_descend = np.all(diffs < 0)
    
    if not (all_ascend or all_descend):
        return False
    
    # Checking diffs b/w levels
    abs_diff = np.abs(diffs)
    
    # abs_diff >=1 returns array, so use np.all with &
    if np.all((abs_diff >= 1) & (abs_diff <= 3)):
        return True
    
    else:
        return False
    
# Part Two    
def dampSafe(input):
    # Go back through original rules
    if isSafe(input):
        return True

    # Remove one element successively and check with original rules
    for i in range(len(input)):
        modded_input = input[: i] + input[i+1 : ]
        if isSafe(modded_input):
            return True

    return False
        
for i in range(data.shape[0]):
    elements = [int(x) for x in data.iloc[i,0].split()]
    
    if dampSafe(elements):
        safe_count += 1
        
print(f"Safe count = {safe_count}")