class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if "0" in [num1, num2]:
            return "0"
        
        res = [0] * (len(num1) + len(num2))
        carry = 0

        for i1 in range(len(num1)-1, -1,-1):
            for i2 in range(len(num2)-1, -1,-1):
                currPosition = i1 + i2 + 1
                digit = int(num1[i1]) * int(num2[i2]) + res[currPosition]

                res[currPosition] = digit % 10 
                res[currPosition - 1] += digit // 10 # add carry over
        
        return "".join(map(str,res)).lstrip("0")