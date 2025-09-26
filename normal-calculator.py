print("1 - Add")
print("2 - subtract")
print("3 - Multiply")
print("4 - Divide")

option = int(input("Choose an option: "))

if(option in[1,2,3,4]):
    num1 = int(input("Enter your first number: "))
    num2 = int(input("Enter your second number: "))

    if (option == 1):
        result = num1 + num2
    elif(option == 2):
        result = num1 - num2
    elif(option == 3):
        result = num1 * num2
    elif(option == 4):
        if num2 != 0:
         result = num1 / num2
        else:
            result="Error! Division by zero."


  
    print("The result of the operation is {}".format(result))
else:
    print("Invalid option entered")   


 
