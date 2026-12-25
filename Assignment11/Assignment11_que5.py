def is_palindrome(num):
    
    if num < 0:
        return False        

    original = num          
    reverse = 0
    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    return original == reverse


def main():
    number = int(input("Enter a number: "))
    if is_palindrome(number):
        print(number, "is a palindrome")
    else:
        print(number, "is not a palindrome")


if __name__ == "__main__":
    main()