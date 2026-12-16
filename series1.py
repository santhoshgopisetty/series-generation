# [3, 3, 6]

def generateSeries(arr, n) :
    arr[0] = 1
    ser = [3, 3, 6]
    j = 0
    for i in range(1, n): 
        arr[i] = ser[j] + arr[i-1]
        j = (j + 1) % 3
    

def main():
    n = 9
    arr = [0] * n
    generateSeries(arr, n)

    for x in arr:
        print(x, end=" ")

    print()


if __name__ == "__main__":
    main()