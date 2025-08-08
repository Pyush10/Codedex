print('Select the shape to find are:')
print('1.Square\n2.Rectangle\n3.Triangle\n4.Circle')
choice = int(input("Which Shape: "))

if choice == 1:
    side = float(input("Enter the side length: "))
    area = side ** 2
    print(f"The area of square is {area}")
elif choice == 2:
    length = float(input("Enter the length: "))
    width = float (input("Enter the width: "))
    area = length * width
    print(f"The area of the rectangle is {area}")
elif choice == 3:
    height = float(input("Enter the height: "))
    base = float(input("Enter the base: "))
    area = (height * base)/2
    print(f"The area of the triangle is {area}")
elif choice == 4:
    radius = float(input("Enter the radius: "))
    area = 3.14 * radius**2
    print(f"The area of the circle is {area}")
else:
    print("Incorrect choice!\nTry again!!!")

