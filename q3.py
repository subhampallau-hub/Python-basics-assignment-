n=float(input("enter the amound"))
member=input("enter member or not ")

# 5,000 discount 15%
if(n>=5000):
    discount=n*15/100
    final=n-discount
    print("the amount is more 5000 then discount 15% ,then prise is:",final)
# member 
if(member=="yes"):
    if(n>=2000 or n<5000):
        discount=n*10/100
        final=n-discount
        print(" discount 10% ,then prise is:",final)
    else:
     print("not discount",n)
if(n==0 or n>200000):
    print("invalid input")
