# task-3 Mail validator
user_mail=input("enter your Gmail").lower().strip()
def validate_mail(mail):
    if "@" in mail and "." in mail:
        if "gmail" in mail and "com" in mail:
            return True
        else:
            return False
    else:
        return False
if validate_mail(user_mail):
    print("user mail is a valid mail")
else:
    print("it is a invalid mail")
    
    