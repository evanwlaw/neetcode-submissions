class Solution:
    def reverse(self, x: int) -> int:
        MAX = 2**30 + (2**30 - 1) # equals 2**31 without overflow
        output = 0
        sign = -1 if x < 0 else 1
        x = abs(x)

        while x:
            digit = x % 10
            x //= 10

            #check if invalid
            if output > (MAX - digit) // 10:
                return 0
            output = output * 10 + digit

        return sign * output