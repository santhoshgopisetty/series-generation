# Find the difference between consecutive elements

# Input:
# 5 8 11 17 20 23 = arr
#           i

# Output:
# 3 3 6 3 3



def generateSeries(arr) :
    n = len(arr)
    nums = []
    for i in range(n-1):
        nums.append(arr[i+1] - arr[i])

    return nums
    
def main():
    arr = [5, 8, 11, 17, 20, 23]
    nums = generateSeries(arr)

    for x in nums:
        print(x, end=" ")

    print()


if __name__ == "__main__":
    main()