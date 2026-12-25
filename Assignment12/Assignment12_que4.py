def num(a):
    for i in range(1,a+1):
        print(i,end=" " )
    print()

def main():
    value=int(input("enter number:"))
    num(value)

if __name__=="__main__":
    main()