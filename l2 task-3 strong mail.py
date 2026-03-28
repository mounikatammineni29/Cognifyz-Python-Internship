#level 2 task-3
user_mail=input("enter your mail").lower().strip()
def val_mail(mail):
    if "@" in mail and "." in mail:
        if "gmail" in mail and "com" in mail:
            return True
        else:
            return False
    else:
        return False
if val_mail(user_mail):
    print("thia is a valid mail")
else:
    print("invalid mail")
