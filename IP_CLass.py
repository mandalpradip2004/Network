#IP Class
ip = input("Enter IP Address: ")
parts = ip.split(".")

if len(parts) != 4:
    print("Invalid IP address format")
else:
    first = int(parts[0])

    if first > 255 or first < 0:
        print("Invalid IP address")

    elif 1 <= first <= 127:
        print("Class A")

    elif 128 <= first <= 191:
        print("Class B")

    elif 192 <= first <= 223:
        print("Class C")

    elif 224 <= first <= 239:
        print("Class D")

    elif 240 <= first <= 255:
        print("Class E")

    else:
        print("Invalid IP")