class Solution:
    def pattern11(self, n):

        for i in range(n):

            if i % 2 == 0:
                start = 1
            else:
                start = 0

            for j in range(i + 1):
                print(start, end=' ')
                start = 1 - start

            print()


# -----------------------------------------
class Solution:
    def pattern11(self, n: int) -> None:
        for i in range(1,n+1):
            for j in range(i):
                print((i+j)%2,end = ' ')
            print()
