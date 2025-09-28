import matplotlib.pyplot as plt

x= [12,22,32,42]
y = [90,110,224,91]

names = ["jan", "feb", "march", "apr"]     #for names under the values

plt.xticks(x, names)
plt.plot(x,y)
plt.show()

#bar chart (there are also many different types of charts)
plt.xticks(x, names)
plt.title("Monthly Sales")
plt.bar(x,y)
plt.show()