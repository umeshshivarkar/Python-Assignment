def sum(a):
    addition=0
    for i in range(1,a+1):
        addition=addition+i
        i+=1
       
        
    print(addition)
    

def main():
    value=int(input("enter the value:"))
    sum(value)

if __name__=="__main__":
    main()