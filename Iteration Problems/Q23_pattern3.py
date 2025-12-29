n=int(input("enter number of rows:"))
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    for j in range(1,i+1):
        print(j,end=" ")

    print()


"""
output
*******
enter number of rows:5
     1 
    1 2
   1 2 3
  1 2 3 4
 1 2 3 4 5

"""