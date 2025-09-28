count = 5   # you can change this to any number

#using
for i in range(count, 0, -1):  #outer loop => row
    for j in range(i):         #inner loop => column
        print("*", end=" ")
    print()


count = 5   # you can change this to any number

#using
for i in range(1,count+1):  #outer loop => row
    for j in range(i):         #inner loop => column
        print("*", end=" ")
    print()