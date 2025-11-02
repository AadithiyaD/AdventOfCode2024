result = 0

with open('input.txt', 'r') as file:
    content = file.read()

i = 0

# Start activated as first mul HAS to be carried out
activate = 1
result = 0

# Go through 4 chars at a time
while i < len(content):
    if content[i:i+4] == "mul(" and activate == 1:
        i += 4 # Move to first digit
        arg1 = ""
        
        # Go through each digit. If non decimal encountered, reset arg1
        while i < len(content) and content[i].isdigit():
            arg1 += content[i]
            i += 1

        # The above loop breaks at non-numeric char
        # Check if thats a ","
        
        # Skip if invalid mul
        if i >= len(content) or content[i] !=",":
            continue
        elif content[i] == ",":
            i += 1 # Move past comma
        
        # Get arg2
        arg2 = ""
        while i < len(content) and content[i].isdigit():
            arg2 += content[i]
            i += 1
        
        # The above loop breaks at non-numeric char
        # Check if thats a ")"
        if i >= len(content) or content[i] !=")":
            continue
        elif content[i] == ")":
            i += 1 # Move past 
        
        if (arg1 and arg2) and activate :
            print(f"Arg1 and arg 2 are = {arg1}, {arg2}, . act deact {activate}")            
            result += int(arg1) * int(arg2)

    # Check for do
    elif content[i:i+4] == "do()":
        activate = 1
        i += 4
    
    # Check for dont
    elif content[i:i+7] == "don't()":
        activate = 0
        i += 7
           
    # Not a mul, continue
    else:
        i += 1
        

            
print(f"Final result = {result}")