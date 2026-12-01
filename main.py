from pyscript import display, document

#CONDITIONAL STATEMENTS: lets program make decisions (true / false? --> does code only when conditions are met)

#python uses indentation (4 spaces) to define code blocks --> wrong indentation wont read


#IF STATEMENT: used to execute code ONLY IF condition is TRUE

battery = 9

if battery < 20:
    display("Charge phone!")


#IF-ELSE STATEMENT: used to execute code if condition is TRUE; executes different code if condition is FALSE

name = "Mikmikk"

if name == "Mikmikk":
    display("Hi babyy, I missed youuu!")
else:
    display("Yow!")
display("How are you?")


#IF-ELIF-ELSE STATEMENT: used when there are multiple conditions to be checked; gives alt codes based on first condition
#CONDITIONALS ARE KINDA LIKE TRAFFIC LIGHTS

light = input("Enter the color of the light: ") # <-- needs a python thingy that vs code doesnt have
# use https://www.online-python.com/ to run stuff that doesnt work here

if light == "green":
    display("Go!")
elif light == "yellow":
# is else if --> FOR MULTIPLE CONDITIONS
    display("Set!")
elif light == "red":
    display("Ready!")

#PYTHON EVALS BY ORDER; IF THE 1ST CONDITION IS TRUE, IT DOESN'T CHECK THE OTHERS

#TABLE
# |   STATEMENT   | DESCRIPTION (its pretty long for a fake table) |
# |---------------|-----------------------------------------------------------------------------|
# |     if        | gives code to execute if condition is true                                  |
# |    elif       | gives code to execute if previous condition is false and this one is true   |
# |    else       | gives code to execute if all previous conditions are false                  |
# |    pass       | place holder; avoid user errors                                             |
# |---------------|-----------------------------------------------------------------------------|

#LOGICAL OPERATORS: combines multiple conditions for complex decision making

x = 4
y = 4
z = 8

if x==z and y==z:
    display("x and y are equal to z")
elif x>y or y>z:
    display("y is greater than z")
else:
    display("y is less than z")