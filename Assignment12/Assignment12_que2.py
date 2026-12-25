def factor(num):
    for i in range(1,num+1):
        if num % i == 0:
            print(i," ")
    print()

def main():
    number = int(input("Enter a number: "))
    print("Factors are:", factor(number))
    
if __name__=="__main__":
    main()