class Solution:
    def pattern12(self, n):

        spaces = 2 * ( n -1 )

        for i in range(1,n+1):

            for j in range(1,i+1):
                print(j, end= "")
            # print()

            for j in range(1, spaces +1):
                print(" ", end = "")

            for j in range(i, 0, -1):
                print(j, end="")
            print()

            spaces -= 2


# -----------------------------
class Solution:
    def pattern12(self, n: int) -> None:
        for i in range(1,n+1):
            for j in range(1,i+1):
                print(j,end = '')
            for h in range(2*(n-i)):
                print(" ",end= '')
            for k in range(i,0,-1):
                print(k,end='')
            print()
