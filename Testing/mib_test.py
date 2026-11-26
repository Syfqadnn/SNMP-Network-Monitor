mib = {
    "1.3.6.1.2.1.1.1.0": "Python SNMP Agent",
    "1.3.6.1.2.1.1.5.0": "SYAFIQ-PC",
    "1.3.6.1.2.1.1.6.0": "IT Room",
    "1.3.6.1.2.1.1.4.0": "admin@local"
}

requested_oid = "1.3.6.1.2.1.1.4.0"

if requested_oid in mib:
    print("OID Found!")
    print(f"Value: {mib[requested_oid]}")
else:
    print("OID Not Found!")