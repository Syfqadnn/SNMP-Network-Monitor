
import socket
import json
import time

# Agent configuration
AGENT_IP = "127.0.0.1"
AGENT_PORT = 161
COMMUNITY = "public"

start_time = time.time()

# MIB data store
mib = {
    "1.3.6.1.2.1.1.1.0": "Python SNMP Monitoring Agent",
    "1.3.6.1.2.1.1.5.0": "SYAFIQ-PC",
    "1.3.6.1.2.1.1.6.0": "IT Room",
    "1.3.6.1.2.1.1.4.0": "admin@local"
}

# Create UDP socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind((AGENT_IP, AGENT_PORT))

print("=" * 40)
print("SNMP Agent Prototype")
print("=" * 40)
print(f"Listening on {AGENT_IP}:{AGENT_PORT}")
print("Waiting for requests...\n")

while True:
    # Receive data from Manager
    data, client_address = server.recvfrom(4096)

    print(f"Request received from {client_address}")

    try:
        # Decode JSON request
        request = json.loads(data.decode("utf-8"))

        request_type = request.get("type")
        requested_oid = request.get("oid")
        community = request.get("community")

        # Prepare response
        response = {
            "type": "RESPONSE",
            "oid": requested_oid,
            "value": None,
            "error": None
        }

        # Validate community string
        if community != COMMUNITY:
            response["error"] = "Invalid community string"

        # Validate request type
        elif request_type != "GET":
            response["error"] = "Unsupported request type"

        # Check OID
        elif requested_oid not in mib:
            response["error"] = "OID not found"

        # Return OID value
        else:
            response["value"] = mib[requested_oid]

        # Send response back to Manager
        response_data = json.dumps(response).encode("utf-8")
        server.sendto(response_data, client_address)

        print(f"Request type : {request_type}")
        print(f"Requested OID: {requested_oid}")
        print(f"Response     : {response}")
        print("-" * 40)

    except json.JSONDecodeError:
        print("Invalid JSON request received")

    except Exception as error:
        print(f"Error: {error}")
