def odd(a):
    for i in range(1,a+1,2):
        if i==0:
            pass
        else:
            print(i)

def main():
    value=int(input("enter the number:"))
    odd(value)

if __name__=="__main__":
    main()