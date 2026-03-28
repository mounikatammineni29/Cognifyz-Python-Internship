#task-2 Temeperature conversion
unit=input("is this temperature in (C or F)").upper()
temp=float(input("enter the temperature"))
if unit == "C":
    converted=round((9*temp)/5+32,1)
    print(f"the {temp}C is equal to {converted}F")
elif unit=="F":
    converted=round((temp -32)*5/9,1)
    print(f"{temp}F is equals to {converted}C")
else:
    print("enter the valid unit")
         