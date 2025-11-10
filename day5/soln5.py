import numpy as np

# Read contents into a var
with open("input.txt") as f:
    content = f.read()

# Split the input file into 2 vars on the basis of th empty line
inputRules, manual = content.split("\n\n")

# Process rules. Strip removes whitespaces, and split splits the data on the basis of new line
rules = []
for line in inputRules.strip().split('\n'):
    a, b = map(int, line.split('|'))
    rules.append((a, b))

midsum = 0
corrected_midsum = 0

# Process each line
for line in manual.strip().split('\n'):
    pages = list(map(int, line.split(',')))
    
    # Get relevant rules for this line
    line_rules = [(a, b) for a, b in rules if a in pages and b in pages]
    
    # Define function to check validity
    def is_valid(pages):
        for a, b in line_rules:
            if pages.index(a) > pages.index(b):
                return False
        return True
    
    # Find validity of original line
    original_valid = is_valid(pages)
    
    if original_valid:
        midsum += pages[len(pages) // 2]
    
    # For part 2, if not valid, sort until valid
    else:
        # Sort using the rules 
        while not is_valid(pages):
            for a, b in line_rules:
                idx_a = pages.index(a)
                idx_b = pages.index(b)
                if idx_a > idx_b:
                    # Swap indices that break the rule
                    pages[idx_a], pages[idx_b] = pages[idx_b], pages[idx_a]
        
        corrected_midsum += pages[len(pages) // 2]

print(f"Part 1 (valid midsum): {midsum}")
print(f"Part 2 (corrected midsum): {corrected_midsum}")