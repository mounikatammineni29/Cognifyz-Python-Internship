#Task 1 is String reversal

def reverse_string(name):
    return name[::-1]
 
name_org=input("enter a string")
reverse_name=reverse_string(name_org)
print("original name is",name_org)
print("reversed string is",reverse_name)
