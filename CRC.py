#CRC

data = input("Enter data: ")
original_data = data
divisor = input("Enter divisor: ")

n = len(divisor)

data = data + "0" * (n - 1)

data = list(data)
divisor = list(divisor)

for i in range(len(data) - n + 1):
    if data[i] == '1':
        for j in range(n):
            if data[i + j] == divisor[j]:
                data[i + j] = '0'
            else:
                data[i + j] = '1'

remainder = ""

for k in range(len(data) - (n - 1), len(data)):
    remainder += data[k]

codeword = original_data + remainder

print("Remainder :", remainder)
print("Codeword :", codeword)