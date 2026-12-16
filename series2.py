def generateSeries(arr, start, end) :
    # WRITE CODE HERE

    for i in range(start, end+1) :
        ones = i % 10
        tens = i // 10
        hung = i // 100

        if (ones % 2 == 0) and (tens == 3 or tens == 7 or tens == 9 or hung == 3 or hung == 7 or hung == 9) :
            arr.append(i)

def generateSeries(arr, start, end) :
    for i in range(start, end+1):
        ser = str(i) # "66" "gowthami"
        if ("3" in ser or "7" in ser or "9" in ser) and int(ser[-1]) % 2 == 0:
            arr.append(i) # 333


def main():
    arr = []
    generateSeries(arr, 1, 999)

    for x in arr:
        print(x, end=" ")

    print()


if __name__ == "__main__":
    main()


# 1 to 999999