def area(length, width):
    return length * width


def main():
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    print("Area of rectangle:", area(length, width))


if __name__ == "__main__":
    main()