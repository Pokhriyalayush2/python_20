# if else statement

a = int(input("enter your age: "))  # input function always returns a string, so we need to convert it to an integer using int() function.

# If statement no : 1
if(a%2 == 0):
    print("a is a even no")
# End of if statement no: 1
if(a>=18):
    print("you are eligible to drive🚗") # if the condition is true then this block of code will be executed. space is indentation is very important in python, it is used to define the scope of the code. in this case, the block of code under if statement is indented, which means it will be executed only if the condition is true.
    print("lets make your license") # this line will be executed only if the condition is true, because it is indented under the if statement.
# If statement no 2:
elif(a<0):
    print("you are entered an invalid negative age") # if the condition is false then elif condition work, this block of code will be executed. space is indentation is very important in python, it is used to define the scope of the code. in this case, the block of code under elif statement is indented, which means it will be executed only if the condition is false and the elif condition is true.

elif(a==0):
    print("you are entering 0 which is not a valid age") # if the condition is false then elif condition work, this block of code will be executed. space is indentation is very important in python, it is used to define the scope of the code. in this case, the block of code under elif statement is indented, which means it will be executed only if the condition is false and the elif condition is true.

else:
    print("❌ you are not eligible to drive") # if the condition is false then else condition work, this block of code will be executed. space is indentation is very important in python, it is used to define the scope of the code. in this case, the block of code under else statement is indented, which means it will be executed only if the condition is false.
    print("wait for some time") # this line will be executed only if the condition is false, because it is indented under the else statement.
# End of If statement no : 2
print("end of the program👋") # this line will be executed regardless of the condition, because it is not indented under any statement.
print(a)