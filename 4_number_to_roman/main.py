"""
เขียบนโปรแกรมแปลงตัวเลยเป็นตัวเลข roman

[Input]
number: list of numbers

[Output]
roman_text: roman number

[Example 1]
input = 101
output = CI

[Example 2]
input = -1
output = number can not less than 0
"""

# สมมติไม่นับวิงคิวลัม

class Solution:

    def number_to_roman(self, number: int) -> str:
        if number <= 0 or number >= 4000:
            return "roman number can not less or equal than 0 or vinculum format"
        
        roman_map = [
            (1000, "M"),
            (900, "CM"), 
            (500, "D"), 
            (400, "CD"),
            (100, "C"), 
            (90, "XC"), 
            (50, "L"), 
            (40, "XL"),
            (10, "X"), 
            (9, "IX"), 
            (5, "V"), 
            (4, "IV"), 
            (1, "I")
        ]
        
        result = ""
        i = 0 
        for value, symbol in roman_map:
            while number >= value:
                result += symbol
                number -= value
        return result
        pass
ex = Solution()
print(ex.number_to_roman(3360))
