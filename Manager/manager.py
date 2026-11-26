
import socket
import json

# Agent configuration
AGENT_IP = "127.0.0.1"
AGENT_PORT = 161
COMMUNITY = "public"

# OID list
oids = {
    "sysDescr": "1.3.6.1.2.1.1.1.0",
    "sysName": "1.3.6.1.2.1.1.5.0",
    "sysLocation": "1.3.6.1.2.1.1.6.0",
    "sysContact": "1.3.6.1.2.1.1.4.0"
}

# Create UDP socket
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Set timeout
client.settimeout(3)

print("=" * 40)
print("SNMP Manager Prototype")
print("=" * 40)

print("\nAvailable OIDs:")

for name, oid in oids.items():
    print(f"{name}: {oid}")

requested_oid = input("\nEnter OID to query: ")

# Build request
request = {
    "type": "GET",
    "community": COMMUNITY,
    "oid": requested_oid
}

# Convert request to bytes
request_data = json.dumps(request).encode("utf-8")

try:
    # Send request to Agent
    client.sendto(request_data, (AGENT_IP, AGENT_PORT))

    print("\nRequest sent to Agent...")
    
    # Receive response
    response_data, address = client.recvfrom(4096)

    # Decode response
    response = json.loads(response_data.decode("utf-8"))

    print("\n========== RESPONSE ==========")

    if response["error"]:
        print(f"Error: {response['error']}")
    else:
        print(f"OID   : {response['oid']}")
        print(f"Value : {response['value']}")

    print("===========================")

except socket.timeout:
    print("\nError: Agent did not respond.")
    print("Check whether the Agent is running.")

finally:
    client.close()
