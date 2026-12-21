n=input("enter username: ")
if len(n)<5:
    print("invalid charater")
elif n.strip()=="":
    print("no space")
elif n.lower()=="admin":
    print("invalid user admin")
else:
    print("it is valid username")