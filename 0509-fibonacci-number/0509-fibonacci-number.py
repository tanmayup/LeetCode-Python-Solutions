class Solution:
    def fib(self, n: int) -> int:
        # if n == 0 or n == 1:
        #     return n
        # return self.fib(n-1) + self.fib(n-2)

        arr = []
        arr.append(0)
        arr.append(1)
        for i in range(n-1):
            arr.append(arr[i] + arr[i+1])

        return arr[n]