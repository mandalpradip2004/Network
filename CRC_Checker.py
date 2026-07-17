#CRC checker 

def crc(data, divisor):
    data = list(data)
    divisor = list(divisor)
    n = len(divisor)

    for i in range(len(data) - n + 1):
        if data[i] == '1':
            for j in range(n):
                data[i + j] = '0' if data[i + j] == divisor[j] else '1'

    return ''.join(data[-(n - 1):])


received_data = input("Enter received data stream: ")
divisor = input("Enter divisor: ")

remainder = crc(received_data, divisor)

print("Remainder:", remainder)

if remainder == "0" * (len(divisor) - 1):
    print("No error detected. Data received correctly.")
else:
    print("Error detected in received data.")