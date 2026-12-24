#"particular business logic" called as function
#set of statements also called as function
#functions are used to "reuse" the business logic
#"def" is the keyword, used to declare the functions

# def greet(): #declare the function using def keyword
#     print("welcome to functions !!!")
#
# greet() #call the function

#four category of function
#1) no parameter no return type
#2)with parameter no return type
#3)no parameter with return type
#4)with parameter with return type

#1-no parameter and no return type
# def addition():
#     num1 = int(input("enter first number: "))
#     num2 = int(input("enter second number: "))
#     result = num1 + num2
#     print(result)
#
# addition()

#2-with parameters and no return type
# def addition(numb1, numb2):
#     result = numb1 + numb2
#     print(result)
#
# addition(100,200)

#3-no parameters with return type
# def addition():
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     result = num1 + num2
#     return result
#
# x=addition()
# print(x)

#4-with parameter & with return type
# def addition(num1, num2):
#     return num1 + num2
#
# x=addition(100,300)
# print(x)

#Types of functions
#1)predefined function 2) user definded functions 3)anonymous functions (lamda)
#functions given by python itself called as predefined functions
#functions defined by user called as user defined functions
#functions without name called as "anonymous" functions (lamda functions)

square = lambda x: x * x
print(square(5))




# def test_func(num1, num2):
#     return num1 + num2, num1 - num2, num1 * num2, num1 / num2
#
# addition, subtraction, multiplication, division = test_func(200, 100)
# print(addition)
# print(subtraction)
# print(multiplication)
# print(division)



# def test_fun():
#     return
# x = test_fun()
# print(x)

#local variable
# def test_fun():
#     num1 = 200
#     print(num1)
#
# test_fun()
# print(num1)

#global variable
# num1 = 200
# def test_fun():
#     print(num1) #200
#
# test_fun()
# print(num1) #200

# num1 = 200
# def test_fun():
#     num1 = 100
#     print(num1) #100 local variable value
# test_fun()
# print(num1) # 200 global variable value

#global variable example
# num1 = 200
# def test_fun():
#     global  num1
#     num1 = num1 + 100
#
# test_fun()
# print(num1)

#closure (inner function accessing outer function variable
# def outer():
#     x=10 #local variable
#     def inner():
#         print(x)
#     inner()
# outer()

# def outer():
#     x=10
#     def inner():
#       # x = x + 5
#        print(x)
#     inner()
#     print(x)
# outer()


