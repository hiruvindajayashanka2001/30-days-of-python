#declare variable
age = 10
height = 5.6
complex_num = 3 + 3j

#area of a triangle
base = float(input("Enter Base :"))
Height = float(input("Enter Height :"))
area_triangle = 0.5 * base * Height
print("Area of triangle : ",area_triangle)

#perimeter of a triangle
a = float(input("Enter side a :"))
b = float(input("Enter side b :"))
c = float(input("Enter side c :"))
triangle_perimeter = a + b + c
print("Triangle Perimeter : ", triangle_perimeter)

#area and perimeter of a reactangle
length = float(input("Enter length : "))
width = float(input("Enter width : "))
reactangle_area = length * width
reactangle_perimeter = (length + width) * 2
print("Rectangle area : ", reactangle_area)
print("Rectangle Perimeter : ", reactangle_perimeter)

#area and circumferences of a circle
pi = 3.14
radius = float(input("Enter radius : "))
circle_area = pi * (radius * radius)
circumferences = 2 * pi *  radius
print("Circle area : ", circle_area)
print("Circumferences : ", circumferences)

