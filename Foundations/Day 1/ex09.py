# 9. File I/O

# Write three lines of text to notes.txt. Then read the file back, print each line with its line number, and print the total line count. Bonus: handle the case where the file doesn't exist.

with open("notes.txt", "w") as f:
    f.write("First Line\n")
    f.write("Second Line\n")
    f.write("Third Line\n")

try:
    with open("notes.txt", "r") as f:
        lines = f.readlines()
    for i, line in enumerate(lines, start=1):
        print(i, line.strip())
    print("Total Lines:", len(lines))
except FileNotFoundError:
    print("file not found")