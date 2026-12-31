
class Solution:
    def medianOf2(self, a, b):
        n = len(a)

        low, high = 0, n

        while low <= high:
            i = (low + high) // 2
            j = n - i

            left1 = float('-inf') if i == 0 else a[i - 1]
            right1 = float('inf') if i == n else a[i]

            left2 = float('-inf') if j == 0 else b[j - 1]
            right2 = float('inf') if j == n else b[j]

            if left1 <= right2 and left2 <= right1:
                return (max(left1, left2) +
                        min(right1, right2)) / 2.0

            elif left1 > right2:
                high = i - 1

            else:
                low = i + 1
