class Solution:
    def reverse(self, x: int) -> int:
        MAX = 2**30 + (2**30 - 1)
        sign = 1 if x >= 0 else -1

        output = 0
        x = abs(x)

        while x:
            digit = x % 10
            x = x // 10

            if output > (MAX - digit )// 10:
                return 0
            output = 10 * output + digit

            if output >= MAX:
                return 0
        

        return output * sign
        