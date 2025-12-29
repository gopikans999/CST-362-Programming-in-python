n=int(input("enter number of rows:"))
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    ch='A'
    for j in range(i):
        print(ch,end=" ")
        ch =chr(ord(ch)+1)
    print()

    """
    output
    *******
    enter number of rows:5
     A 
    A B
   A B C
  A B C D
 A B C D E
    """