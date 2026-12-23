#variables - variables are used to store the data

#int (integer)
# num1 = 200
# num2 = 100
# add = num1 + num2
# print("Addition :",add)

# num3 = -1000
# print("Negative :",num3)

#String can be represent in 3 ways double qoutes, single quote, triple quote(used to define paragraph)
# sub1 = "ML"
# sub2 = 'DL'
# sub3 = """
#     NLP (Natural Language Processing)
#     Gen AI (Generative AI)
#     Agetic AI
# """
# print(sub1)
# print(sub2)
# print(sub3)

#float
# price = 99.99
# pi = 3.14
# print(price)
# print(pi)

# print(type(num1))
# print(type(price))

# Boolean. True "(1)" / False "(0)"
# is_logged = True
# is_logout = False
# print(is_logged)
# print(is_logout)
# print(10 > 5)
# print(True == 1)
# print(False == 0)

# Complex
# Electric Circuit
# Machine Learning
# c = 3 + 4j
# print(c.real)
# print(c.imag)

# name = "AshokIT"
# print(name[0])
# print(len(name))
# print(name.upper())
# x = name.lower()
# print(x)
# print(name) #immutable


# list = [10,20,30,40,50]
# list.append(60)
# list.remove(30)
# list[0] = 1000
# print(list)  mutable

# list = [1000,2000,3000,4000,5000]
# for num in list:
#     print(num)

# print(type(list))

# tuple = (1,2,3)
# print(tuple)
# print(tuple[0])
# tuple[0] = 1000
# print(tuple) //immutable

# s = {1,2,2,3,3,4}
# print(s)

# s1 = {2,1,1,5,5,4,4,4,3,10}
# print(s1)

# languages = {
#     "frontend" : "ReactJS",
#     "backend" : "Boot",
#     "database" : "MongoDB",
#     "cloud" : "Azure",
#     "AI" : "Gen AI"
    
#  }
# print(languages["frontend"])
# languages["Upcoming"] = "Agents"
# print(languages)

# calculator = {
#     "+" : lambda num1,num2:num1+num2
# }
# print(calculator["+"](200,100))
#
# name = "Python"
# print(name[0],name[-1])
# print(name[2],name[-4])
# print(name[0:3]) #0 will be included and 3 will be excluded concept of slicing
# print(name[:4]) #Pyth
# print(name[2:]) #thon
# print(name[::-1]) #print reverse order from n to P

# name = "Q" + name[1:] #string is immutable - can't modify
# print(name) #Qython

# msg1 = "Hello"
# msg2 = " World"
# print(msg1 + msg2) #concatenation Hello World
# print(msg1 * 3) # HelloHelloHello repeat msg 3 times

# test1 = "WELCOME"
# print(test1)
# print(test1.count("E"))
# print(test1.lower())
# print(test1.index("E")) #find the index of Letter , first occurance
# print(test1.find("E")) # search operation

# str = "a,b,c"
# print(str.split(",")) #['a', 'b', 'c']
# print(str.replace("a","x")) #x,b,c

# str = ["welcome","to","Gen AI"]
# print(" ".join(str)) #welcome to Gen AI (join the string using space any valid option we can give here)

# str = " hello "
# print(str.strip()) #hello  (using strip() function we are able to remove the while spaces

# name = "Samba"
# print("Hello {}".format(name)) #Hello Samba (format is used to format the string it is longer format)

# name = "Samba"
# print(f"Hello {name}") #Hello Samba (format is used to format the string it is the shorter format)

# str = "madam"
# res = "Palindrome" if str == str[::-1] else "Not a palindrome"
# print(res) # Palindrome (if str and reverse str[::-1] are equal the result stored to res if not equal the result Not a palindrome stored to result)

# str = "banana"
# print(set(str)) # {'n', 'a', 'b'} (set is used to remove the duplicate elements)
# print("".join(set(str))) #nba

# str1 = "listen"
# str2 = "silent"
# res="Anagram" if sorted(str1)==sorted(str2) else "Not Anagram"
# print(res) #Anagram (if str1 and str2 have same characters than we can call that as Anagram)

# print(ord('A')) #65 when we are converting A to Aski value we will use ord() function
# print(chr(65)) #A when we want to convert Aski to character we will use chr() function

# for ch in "python":
#     print(ch)
# out put of the for loop iteration
# p
# y
# t
# h
# o
# n

#Boolean (it has true or false , true means 1 , false means 0)
# flag = True
# flag1 = False
# print(type(flag)) #<class 'bool'> (we can print the type of datatype using type() function)

# print(True + True) #2
# print(True - True) #0
# print(True * True) #1
# print(True / True) #1.0
# print(True // True) #1
# print(True ** True) #1
# print(True % True) #0
# print(True >= True) #True
# print(True < True) #False
# print(True <= True) #True
# print(True == True) #True
# print(True != True) #False
# print(True != False) #True
# print(False == True) #False
# print(False * 5) #0
# print(False + 10) #10
#print(3>2>1) #True
#print(1<2<3) #True

#None
#empty / no result type
# x = None
# print(type(x)) #<class 'NoneType'>
# print(x) #None
# print(x + 10) #Err
#We will get the below Error
# print(x + 10)
#           ~~^~~~
# TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'

#type conversation
x=int(10.5)
print(x) #10
y=float(5)
print(y) #5.0
z=str(100)
print(z) #100
