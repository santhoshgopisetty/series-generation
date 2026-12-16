# 1 -2 3 -4 5 -6, 7, -8..............

[1, -2, 3, -4, 5, -6]
                  
def generateSeries(arr, n) :
    sign = -1
    for i in range(n):
        arr[i] = i + 1
        
        if i % 2 != 0:
            arr[i] = arr[i] * sign


def generateSeries(arr, n) :
    sign = -1
    arr[0] = 1
    for i in range(1, n):
        arr[i] = abs(arr[i-1]) + 1

        if i % 2 != 0:
            arr[i] = arr[i] * sign
    
def main():
    n = 6
    arr = [0] * n
    generateSeries(arr, n)

    for x in arr:
        print(x, end=" ")

    print()


if __name__ == "__main__":
    main()