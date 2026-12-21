mark=[78,35,92,40,61]
print("mark in list",mark)
print(type(mark))
s=tuple(mark)
print("mark in tuple",s)
print(type(s))

print("highest mark:",max(s))
print("highest mark:",min(s))

#at last 40 mark    *******************************************************************
count=s.count(78)+s.count(92)+s.count(61)+s.count(40)# imp
print("at list 40 mark:",count)

# chack the number is 0-100 or not   ******************************************
valid=all(0<=s<=100 for s in s)
print("valid",valid)

# chang in list     ******************************************
mark[0]=60
print(mark) 
# chang in tuple     ****************************
s=s[:1]+(99,)+s[2:] # imp
print(s)

