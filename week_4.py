#Functions in python
def malaria():
    result = input("Please enter test result: ")
    if result == "+1":
        print("please take antiparasitic and antibiotics")
    if result == "+2":
        print("please take lumenfantrine with PC")
    elif result == "+3":
        print("please take Mefloquine with PC")
malaria()
#getting variables for drugs
drugs = ["Antibiotics", "PC", "Artamether", "Quinine"]
for x in drugs:
    print(x)
result2 = input("Please enter blood test result: ")
if result2 == "GB":
    print("please you cannot take this drug again. please see a Doctor")
malaria()