from netmiko import ConnectHandler
r3 = {"device_type": "cisco_ios",
   "ip": "192.168.1.103",
   "username": "student",
   "password": "Meilab123",
   "port": "22"}
r4 = {"device_type": "cisco_ios",
   "ip": "192.168.1.104",
   "username": "student",
   "password": "Meilab123",
   "port": "22"}
for device in (r3, r4):
  net_connect = ConnectHandler(**device)
  output = net_connect.send_command("show interface description")
  net_connect.disconnect()
  print("-"*100)
  print(output)
  print("-"*100)

