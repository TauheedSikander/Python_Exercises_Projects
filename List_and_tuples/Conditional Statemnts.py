from xml.dom.minidom import ProcessingInstruction

height =float(input("Enter your height(in Meters):\n"))
weight =float(input("Enter your Weight(in Kgs):\n"))

BMI = weight / (height * height)

if BMI <=18.5:
    print("Under Weight")
elif BMI > 18.5 or BMI <=24.9:
    print("Normal Weight")
elif BMI > 24.9 or BMI <= 29.9:
    print("Over Weight")
else:
    print("Obesity")