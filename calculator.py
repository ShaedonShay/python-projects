while True:
  num1 = float(input("Enter your first number: "))
  operator = input("Chose your operator (+,-,x,/): ")
  num2 = float(input("Enter your second number: "))
  
  
  
  if operator == "+":
    print(num1+num2)
  
  elif operator == "-":
    print(num1 - num2)
  
  elif operator == "x":
    print(num1 * num2)
  
  elif operator == "/":
    if num2 == 0:
      print("cannot divide by zero")
    else:
      print(num1/num2)
    
  
  else:
    print("invalid operation")

  choice = input("Do you want to continue? (yes/no): ")

  if choice.lower() == "no":
    break