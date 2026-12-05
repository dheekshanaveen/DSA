class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MIN, INT_MAX = -2**31, 2**31 - 1
        
        # Only case that overflows 32-bit signed integer range
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX
            
        negative = (dividend < 0) != (divisor < 0)
        a, b = abs(dividend), abs(divisor)
        quotient = 0
        
        while a >= b:
            temp = b
            multiple = 1
            # Double temp until the next double would exceed a
            while a >= (temp << 1):
                temp <<= 1
                multiple <<= 1
                
            a -= temp
            quotient += multiple
            
        return -quotient if negative else quotient