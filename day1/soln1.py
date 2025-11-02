import pandas as pd

## Part one
# Load data
data = pd.read_fwf("inputData.txt", header=None)

# Load columns
col1 = data.iloc[:,0]
col2 = data.iloc[:,1]

# Sort columns
sorted_col1 = col1.sort_values(ascending=True, ignore_index=True)
sorted_col2 = col2.sort_values(ascending=True, ignore_index=True)

# Pair and calc distance
paired_data = [[sorted_col1[i], sorted_col2[i]] for i in range(len(sorted_col1))]
total_distance = 0

for i in paired_data:
    a, b = i
    total_distance += abs(a-b)
    
print(f"The total distance is = {total_distance}")

## Part Two
similarity = 0

# For each element in col1, find its count in col2 and update score
for i in sorted_col1:
    counts = sorted_col2.value_counts().get(i, 0)
    
    similarity += i * counts
    
print(f"The similarity score is = {similarity}")