# OFFICE EMPLOYEE DETAIL

emp1 = "Josheph"
emp2 = "Pankaj"
emp3 = "Ravi"
emp4 = "Rahul"

name= input("Enter employee name : ")

if (emp1.lower() in name.lower())or(emp2.lower() in name.lower())or(emp3.lower() in name.lower())or(emp4.lower() in name.lower()):
    print("They are office employee")
    if (emp1.lower() in name.lower()):
        print("*He is promoted to Assistant officer")

elif (name.lower() == "rajiv"or name.lower() == "sourav"):
    print("Assistant officer ")
elif (name.lower == "Rohit sharma"):
    print("Head of department")


else:

    print("They are NOT Part")
    