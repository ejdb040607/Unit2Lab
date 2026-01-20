# String Manipulatora
# Evan Blanton
# 1/20/2026

print("This program will take a string, print it out, and then print it out backwards.")
og_string = input("Please enter a string: ")

reversed_string = og_string[::-1]

print(f"{og_string}\n{reversed_string}")
print(f"The original string has {len(og_string)} characters.")