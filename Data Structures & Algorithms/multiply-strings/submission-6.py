class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if "0" in [num1, num2]:
            return "0"
        n1, n2 = len(num1), len(num2)
        output = [0] * (n1 + n2)

        for i1 in range(n1-1,-1,-1):
            for i2 in range(n2-1,-1,-1):
                pos = i1 + i2 + 1

                digit = int(num1[i1]) * int(num2[i2]) + output[pos]
                output[pos] = digit % 10
                output[pos-1] += digit // 10
        
        return "".join(map(str,output)).lstrip("0") 
            
