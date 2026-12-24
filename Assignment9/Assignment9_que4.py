def cube(a):
    return a*a*a

def main():
    value=int(input("enter number:"))
    number=cube(value)
    print(number)

if __name__=="__main__":
    main()