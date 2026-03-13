#35.

name= input("enter your name for job eligibility: ")
age=int(input("enter your age: "))
height=int(input("enter your height: "))
weight=int(input("enter your weight: "))

if (age>=18):
    if(height>=160):
        if(weight>=60):
            print(name, "congrats you are selected")
        else:
            print(name, "Sorry you are rejected")    
    else: 
        print(name, "Sorry you are rejected")
else:
    print(name, "Sorry you are rejected")

#36.

name= input("enter your name for admission: ")
age=int(input("enter your age: "))
mark=int(input("enter your marks: "))

if(age>=17 and mark>=60):
    print(name, "Congrats, admission successful")
else:
    print(name, "Sorry, admission not successful")

#37.

name= input("enter your name for sports selection: ")
age=int(input("enter your age: "))
height=int(input("enter your height: "))
weight=int(input("enter your weight: "))

if (age>=16):
    if(height>=50):
        if(weight>=60):
            print(name, "congrats you are selected")
        else:
            print(name, "your weight is not eligible")    
    else: 
        print(name, "Sorry your height is not eligible")
else:
    print(name, "Sorry your age is not eligible")

#38.

day=int(input("enter today's number: "))

match day:
    case 1:
        (print("sunday"))
    case 2:
        (print("monday"))
    case 3:
        (print("tuesday"))
    case 4:
        (print("wednesday"))
    case 5:
        (print("thursday"))
    case 6:
        (print("friday"))
    case 7:
        (print("saturday"))

#39.

color=int(input("enter color numbe: "))

match color:
    case 1:
        (print("The color is Red"))
    case 2:
        (print("The color is blue"))
    case 3:
        (print("The color is green"))

#40.

fruit=int(input("enter fruit number: "))

match fruit:
    case 1:
        (print("The fruit is apple"))
    case 2:
        (print("The fruit is mango"))
    case 3:
        (print("The fruit is orange"))
    case 4:
        (print("The fruit is banana"))
    
   