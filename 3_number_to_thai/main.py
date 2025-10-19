"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    def number_to_thai(self, number: int) -> str:

        if number < 0:
            return "number can not less than 0"
        if number == 0:
            return "ศูนย์"
        if number > 10_000_000:
            return "number can not more than 10,000,000"

        th_num = ["", "หนึ่ง", "สอง", "สาม", "สี่", "ห้า", "หก", "เจ็ด", "แปด", "เก้า"]
        th_unit = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน", "ล้าน"]

        result = ""
        digits = list(str(number))
        digits = [int(d) for d in digits]
        length = len(digits)

        for i in range(length):
            d = digits[i]
            pos = length - i - 1 

            if d == 0:
                continue
            if pos == 0:
                if length > 1 and d == 1:
                    result += "เอ็ด"
                else:
                    result += th_num[d]
            elif pos == 1:
                if d == 1:
                    result += "สิบ"
                elif d == 2:
                    result += "ยี่สิบ"
                else:
                    result += th_num[d] + "สิบ"
            else:
                result += th_num[d] + th_unit[pos]
        return result
        pass
ex = Solution()
print(ex.number_to_thai(12001))