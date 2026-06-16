import os
user=input("enter the name of the file:")
try:
    if not os.path(user):
        print("file not found")
    else:
        print("file found")

except:
    with open(f"{user}","r") as f:
        if not f.read():
            print("file is empty")
        else:
            print(len(f.readlines()))
finally:
    print("completed")