# generate arithematic series with 
# increasing difference between the numbers
# 1, 3, 6, 10, 15, 21, 28...

def generateSeries(arr, n) :
    diff = 1
    arr[0] = 1
    for i in range(1, n) :
        arr[i] = arr[i-1] + diff
        diff += 1

def main():
    n = 20
    arr = [0] * n
    generateSeries(arr, n)

    for x in arr:
        print(x, end=" ")

    print()


if __name__ == "__main__":
    main()