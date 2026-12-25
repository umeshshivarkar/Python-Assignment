def number(num):
    num= abs(num)
    if num==0:
        return 1

    count=0
    while num>0:
        num=num//10
        count+=1
    return count

def main():
    num=int(input("enter number:"))
    result=number(num)
    print("number of digits:",result)

if __name__=="__main__":
    main()