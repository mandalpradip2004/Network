import ipaddress
ip_input = input("Enter ip Address : ")
first_octed = int(ip_input.split(".")[0])
if 1 <= first_octed <= 127 :
    prefix = 8
elif 128 <= first_octed <= 191 :
    prefix = 16
elif 192 <= first_octed <= 223 :
    prefix = 24
else :
    print("Not a valid Class A,B or C Address")
    exit()

network = ipaddress.ip_network(f"{ip_input}/{prefix}",strict=False)
hosts = list(network.hosts())
print("Subnet Mask : ",network.netmask)
print("\n Network id : ",network.network_address)
print("\n Broadcast id : ",network.broadcast_address)
print("\n Valid ip Range : ",hosts[0] ,"to", hosts[-1])
print("\n No. of Hosts : ",len(hosts))