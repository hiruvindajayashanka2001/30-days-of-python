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

#String length comparison
print(len("python") != len("dragon"))


#Check 'on' in both words
print('on' in 'python' and 'on' in 'dragon')


#Check if jargon is in sentence
sentence = "I hope this course is not full of jargon."
print('jargon' in sentence)


#Confirm 'on' exists in both
print('on' in 'python' and 'on' in 'dragon')


#Length conversion
length_python = len("python")
print(float(length_python))
print(str(length_python))


#Check if number is even
num = int(input("Enter a number: "))
print(num % 2 == 0)


#Floor division comparison
print(7 // 3 == int(2.7))


#Type comparison
print(type('10') == type(10))


#Compare int('9.8') to 10 (this causes error, so handle safely)
try:
    print(int('9.8') == 10)
except:
    print("Cannot convert '9.8' to int directly")


#Weekly earning calculator
hours = float(input("Enter hours: "))
rate = float(input("Enter rate per hour: "))
pay = hours * rate
print("Your weekly earning is", pay)


#Seconds lived
years = int(input("Enter number of years you have lived: "))
seconds = years * 365 * 24 * 60 * 60
print("You have lived for", seconds, "seconds.")


#Power table
print("1 1 1 1 1")
for i in range(1, 6):
    print(i, 1, i, i**2, i**3)

