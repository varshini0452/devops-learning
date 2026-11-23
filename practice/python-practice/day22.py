print("Hello, DevOps!")
print("Starting Python learning")
print("\n")

#Variables
myname = "Varshini"
server_name = "web-server-01"
cpu_usage = 91

print(f"Hello, I am {myname}")
print(f"Server Name: {server_name}")

if cpu_usage >= 90:
    print("CPU usage is very high")
elif cpu_usage >= 75:
    print("CPU usage is high")
else:
    print("CPU usage is normal")
print("\n")

#Conditional Statements

servers = ["web1", "web2", "web3"]

for server in servers:
    print(f"Checking server: {server}")
