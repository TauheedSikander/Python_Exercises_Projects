# f = open("file.txt")
# print(f.read())

f = open("file.txt", "w")
f.write("This will over write the text")

f = open("file.txt", "a")
f.write("\nThis will append the text in the file")

f = open("file.txt")
print(f.read())

print("#######################################")

# f = open("file2.txt", "x")
# f.write("This is a new file")

f = open("file2.txt")
print(f.read())