def ChkGreater(a,b):
    if(a>b):
        return a
    elif(b>a):
        return b
    else:
        return None

def main():
    no1=int(input("Enter first value:"))
    no2=int(input("Enter first value:"))
    result=ChkGreater(no1,no2)
    if result != None:
        print("Greater number is:",result)

    else:
        print("both number are equal")
if __name__ == "__main__":
    main()