# 7. Reverse Integer

import math
def reverse(self, x: int) -> int:
    res = 0
    flag = 1
    if x < 0:
        flag = -1
        x *= -1
    while x != 0:
        tmp = x % 10
        x //= 10
        if flag == 1:
            if (math.pow(2, 31) - tmp) / 10 <= res:
                return 0
        else:
             if (math.pow(2, 31) + 1 - tmp) / 10 <= res:
                return 0
        res = res * 10 + tmp
    return res * flag 

    

print(reverse("", 1463847412))