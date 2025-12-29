n=int(input("enter number of rows:"))
ch='A'
for i in range(1,n+1):
    print((ch + " ")*i)
    ch = chr(ord(ch)+1)


"""
output
******
enter number of rows:5
A 
B B 
C C C 
D D D D
E E E E E

"""