n=int(input("enter the number of rows:"))
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))

"""
output
*****
enter the number of rows:5
    *
   ***
  *****
 *******
*********
"""