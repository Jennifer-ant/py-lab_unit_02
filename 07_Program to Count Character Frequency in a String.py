#Aim: To count the frequency of characters in a string.
#Program:
text = "python"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

print(frequency)
