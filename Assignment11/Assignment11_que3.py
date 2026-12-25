def sum(num):
    num=abs(num)
    total=0
    while num>0:
        digit=num%10
        total+=digit
        num=num//10
    return total

def main():
    number=int(input("enter number:"))
    print("Sum pf digits:",sum(number))

if __name__=="__main__":
    main()
