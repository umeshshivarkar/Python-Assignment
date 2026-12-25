def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

def main():
    num1=int(input("enter first number:"))
    num2=int(input("enter second number"))

    print("Addition:", add(num1, num2))
    print("Subtraction:", sub(num1, num2))
    print("Multiplication:", mul(num1, num2))
    print("Division:", div(num1, num2))
  
if __name__ == "__main__":
    main()