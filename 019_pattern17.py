class Solution:
    def pattern17(self, n):
        alpha = list("ABCDEFGHIJKLMNOPQRSTUVWX")

        for i in range(n):
            for j in range(n-i-1):
                print(" ",end = '')
            for j in range(0,i):
                print(alpha[j] , end = "")
            for j in range(i,-1,-1):
                print(alpha[j], end = "")
            # for j in range (n-i-1):
            #     print("-", end = '')
            print()


#----------------------------------------------
class Solution:
    def pattern17(self, n: int) -> None:
            for i in range(n):
                for j in range(n-i-1):
                    print(" ",end='')
                for k in range(65,65+i+1):
                    print(chr(k),end = '')
                for j in range(65+i-1,64,-1):
                    print(chr(j),end = "")
                print()
    

    
