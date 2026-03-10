num1 = float(input("Enter first number: "))
operator = input("The operator(+,-,*,/.%,**):")
num2 = float(input("Enter second number: "))   


if operator == "+":
    Result = num1  +num2
elif operator == "-":
    Result = num1 - num2
elif operator == "*":
    Result = num1 * num2
elif operator == "/":
    Result = num1 /num2
elif operator == "%":
    Result = num1 % num2
elif operator == "**": 
    Result = num1 ** num2
else :
   print("invalid inputs ")    
print(Result)           
