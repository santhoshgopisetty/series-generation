# 3, -8, 15, -24, 35, -48, 63................
#    5  7.  9.  11.  13.  15

# [3, 8, 15, 24, 35, 48]
#     i

# Input:
# n = 5

# Output:
# 3, -8, 15, -24, 35


# import math
# [3, -8, 0, 0, 0, 0]
#         i


def generateSeries(arr, n) :
    diff = 5
    arr[0] = 3
    sign = -1
    for i in range(1, n):
        arr[i] = abs(arr[i-1]) + diff
        diff += 2
        
        if i % 2 != 0:
            arr[i] = arr[i] * sign

    
    
def main():
    n = 5
    arr = [0] * n
    generateSeries(arr, n)

    for x in arr:
        print(x, end=" ")

    print()


if __name__ == "__main__":
    main()