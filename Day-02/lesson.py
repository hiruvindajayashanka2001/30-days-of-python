#use print and len
print("Hello world") #single argument
print("Hello",",","world") #multiple argument
print(len("Hello world")) #can only pass one argument

#declaring multiple variables in one line
first_name, last_name, country, age = "Hiruvinda" , "jayashanka", "Sri Lanka", 24
print(first_name, last_name, country, age)

#getting user inputs/*

# first_name = input("Enter you'er name : ")
# age = input("Enter you'er age : ")
# print(first_name, age)


#str to int 
num_str = "10"
num_float = float(num_str)
num_int = int(num_float)
print(num_int)

#str to list
name_str = 'hasitha'
name_str_to_list = list(name_str)
print(name_str_to_list)

raduis = 10
pi = 3.12
area_of_circle = pi * raduis * raduis
print(area_of_circle)