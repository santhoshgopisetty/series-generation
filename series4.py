# Print elements at alternate positions

# Input:
# 10 20 30 40 50 60 


# Output:
# 10 30 50

def generateSeries(arr) :
    n = len(arr)
    nums = []
    for i in range(0, n, 2):
        nums.append(arr[i])
    return nums

def main():
    arr = [10, 20, 30, 40, 50, 60]
    nums = generateSeries(arr)

    for x in nums:
        print(x, end=" ")

    print()


if __name__ == "__main__":
    main()