def fact(a):
    total=1
    for i in range(1,a+1):
        total=total*i
        i+=1
    print(total)

def main():
    value=int(input("Enter the value:"))
    fact(value)

if __name__=="__main__":
    main()