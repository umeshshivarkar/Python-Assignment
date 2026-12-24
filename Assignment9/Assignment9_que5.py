def division(a):
    if(a%3==0 and a%5==0):
        return True
    else:
        return False

divide=division(15)

def main():
    value=int(input("enter the number:"))
    divide=division(value)
    
    if(divide==True):
        print("Number is divisible by 3 and 5")

    else:
        print("Number is not divisible by 3 and 5")


if __name__=="__main__":
    main()