def to_binary(num):
    if num == 0:
        return "0"

    binary = ""
    while num > 0:
        binary = str(num % 2) + binary
        num = num // 2
    return binary


def main():
    number = int(input("Enter a number: "))
   
    print("Binary:", to_binary(number))


if __name__ == "__main__":
    main()