number = input("Input a number: ")


#For error handling
try:
    number = float(number)
    print(number)
except:
    print("Invalid number")

# FUNCTION MAKING
# using "def"
def call(person):
    print("hello" + person)

call(" tauheed")