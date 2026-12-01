from pyscript import display, document

#CONDITIONAL STATEMENTS: lets program make decisions (true / false? --> does code only when conditions are met)
battery = 9

if battery < 20:
    display("Charge phone!")
else:
    display("Still good!")

#python uses indentation (4 spaces) to define code blocks

#IF STATEMENT: used to execute code ONLY IF condition is TRUE


#IF-ELSE STATEMENT: used to execute code if condition is TRUE; executes different code if condition is FALSE

name = "Mikmikk"

if name == "Mikmikk":
    display("Hi babyy")
else:
    display("Yow!")
display("How are you?")


#IF-ELIF-ELSE STATEMENT: used when there are multiple conditions to be checked; gives alt codes based on first condition
#CONDITIONALS ARE KINDA LIKE TRAFFIC LIGHTS

light = str(input("Enter the color of the light: "))

if light == "green":
    display("Go!")
elif light == "yellow":
# is else if --> FOR MULTIPLE CONDITIONS
    display("Set!")
elif light == "red":
    display("Ready!")
