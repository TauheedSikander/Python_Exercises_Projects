# #LISTS (CAN BE CHANGED)
# students = ["ali","lili","nina"]
# print(type(students))
#
# print(students[-1])
#
# students[0] = "faheem"
# print(students[:3])
#
# students.insert(0,"peter")
#
# print(students[:4])
#
# students2 = ["Mary","wali"]
# print(students + students2)
#
#
# #TUPLES (THEY DONT CHANGE)
# months = ("Jan","Feb","March","Apr","May")
# print(type(months))
# print(months[:3])
##months[0] = "faheem"      this cannot be done
## also we can not add list with a tuple

# EXERCISE 0F LIST AND TUPLES
dob = input("Enter Your DOB: ")

months = ["JANUARY","FEBRUARY","MARCH","APRIL","MAY","JUNE","JULY","AUGUST","SEPTEMBER","OCTOBER","NOVEMBER","DECEMBER"]

index = int(dob[3:5]) - 1

print("You are Born in: ",months[index])

##Problem 02
people = ["ali","osama","farhan","moiz"]

user_inp = input("Enter your name: ")
people.append(user_inp)

print(people)











