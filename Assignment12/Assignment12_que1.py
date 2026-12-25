def check(char):
    if(char=="a" or char=="e"or char=="i" or char=="o" or char=="u"):
        return True
    else:
       return False

def main():
    char=input("enter character:")
    result=check(char)
    if result==True:
        print("vowel")

    else:
        print("consonant")

if __name__=="__main__":
    main()