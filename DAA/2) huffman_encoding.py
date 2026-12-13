text = input("Enter a string: ")

# Count frequency of each character
nodes = []

for ch in text:
    found = False

    for node in nodes:
        if node[1] == ch:
            node[0] = node[0] + 1
            found = True
            break

    if found == False:
        nodes.append([1, ch, None, None])


# Build Huffman Tree
while len(nodes) > 1:

    nodes.sort(key=lambda x: x[0])

    left = nodes.pop(0)
    right = nodes.pop(0)

    new_node = [
        left[0] + right[0],
        None,
        left,
        right
    ]

    nodes.append(new_node)


# Generate Huffman Codes
codes = {}

def generate_codes(node, code):

    if node[1] != None:
        codes[node[1]] = code
        return

    generate_codes(node[2], code + "0")
    generate_codes(node[3], code + "1")


if len(nodes) > 0:
    generate_codes(nodes[0], "")

    # Handle single character input
    if len(codes) == 1:
        for ch in codes:
            codes[ch] = "0"


# Display Huffman Codes
print("Huffman Codes:")

for ch in codes:
    print(ch, ":", codes[ch])


# Encode the original string
encoded = ""

for ch in text:
    encoded = encoded + codes[ch]

print("Encoded String:", encoded)

#VIVA QUESTIONS - 

# Q1. What is Huffman Encoding?
# A: Huffman Encoding is a lossless data compression technique. It assigns shorter codes to frequently occurring characters.

# Q2. Which strategy is used in Huffman Encoding?
# A: It uses the Greedy Strategy. It selects the two characters with the smallest frequencies at each step.

# Q3. What is a greedy algorithm?
# A: A greedy algorithm makes the best possible choice at each step. It tries to reach an optimal solution.

# Q4. What is frequency in Huffman Encoding?
# A: Frequency means the number of times a character appears in a string. It is used to generate Huffman codes.

# Q5. What is a Huffman Tree?
# A: It is a binary tree used to generate Huffman codes. Its leaves represent characters.

# Q6. What is a binary code?
# A: A binary code consists of only 0s and 1s. Huffman Encoding uses these codes to represent characters.

# Q7. What is a prefix code?
# A: A prefix code is a code in which no character's code is the starting part of another character's code.

# Q8. Why do we use 0 for left and 1 for right?
# A: These are conventions used to generate binary codes. We can also reverse them as long as we remain consistent.

# Q9. What is the time complexity of Huffman Encoding?
# A: The standard priority-queue implementation takes O(n log n) time. Our simple sorting implementation takes O(m × n + n² log n).

# Q10. Where is Huffman Encoding used?
# A: It is used in lossless data compression. Examples include file compression formats and compression algorithms.
