def table(a):
    sum=0
    for i in range(1,11):
        sum=a*i
        i+=1
        print(sum)

def main():
    value=int(input("Enter the value :"))
    result=table(value)

if __name__=="__main__":
    main()
