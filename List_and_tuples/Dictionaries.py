person = {"F_name": "Tauheed", "L_name": "Sikander", "Year": "2009"}       #dictionary created
#
# #to call something
# print(person["F_name"])     #key values will be used to call the data
#
# #To change any data in the dictionary
# person["Year"] = 2006
#
# print(person)
#
# #adding a new property or key pair
# person["Martial_status"] = "Student"
#
# print(person)
#
# #Can add any datatype number in the dictionary
# #adding list
#
# person["fav_car"] = ["BMW","Porsche","Pagani"]
#
# print(person)
#
# print(person["fav_car"])
#
# #if you are calling something that doesnt exist
# print(person.get("age","invalid input"))
# print(person.get("fav_car","invalid input"))

#person.clear() erases all the info

#EXERCISE
Person = {"name": "Tauheed", "gender": "Male", "age": "19", "address": "B Block", "phone number": "03002331669"}

inp = input("What do you want to check? \nname\ngender\nMale\nage\naddress\nPhone Number\n").lower()

print(Person.get(inp,"\nInvalid Input!\nPlease try again"))
