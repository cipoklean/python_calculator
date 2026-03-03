while True:
    first_num = int(input("Enter a number: "))
    arithmetic_operation = input("Enter simply arithmetic operation (+/*/÷/-): ")
    second_num = int(input("Enter a number: "))


    if arithmetic_operation == "+":
        result = first_num + second_num
    elif arithmetic_operation == "*":
        result = first_num * second_num
    elif arithmetic_operation == "÷":
        result = first_num / second_num
    elif arithmetic_operation == "-":
        result = first_num - second_num
    else:
        print("Invaild input. Check your input")
    
    print(f"Your answer:", result)
    
    continue_to = input("\nWant to continue? (Yes/No): ").lower()
    
    if continue_to == "no":
         print("Goodbye")
         break