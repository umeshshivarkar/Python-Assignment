def area_circle(radius):
    return 3.14 * radius * radius


def main():
    radius = float(input("Enter radius: "))
    print("Area of circle:", round(area_circle(radius), 2))


if __name__ == "__main__":
    main()