# Problem-3.py
if __name__ == "__main__":
    a = int(input("Enter a number: "))
    count = a if a % 2 != 0 else a - 1
    result = [2*i - 1 for i in range(1, count+1, 2)] if a > 1 else [1]
    # Adjust to match given pattern
    result = [2*i - 1 for i in range(1, (a+1)//2 + 1)]
    print(", ".join(map(str, result)))
