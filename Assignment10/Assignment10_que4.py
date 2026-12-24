def even(a):
    for i in range(0,a+1,2):
        if i==0:
            pass
        else:
            print(i)

def main():
    value=int(input("enter the number:"))
    even(value)

if __name__=="__main__":
    main()