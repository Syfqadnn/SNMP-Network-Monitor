mib = {
    "1.3.6.1.2.1.1.1.0": "Python SNMP Agent",
    "1.3.6.1.2.1.1.5.0": "SYAFIQ-PC",
    "1.3.6.1.2.1.1.6.0": "IT Room",
    "1.3.6.1.2.1.1.4.0": "admin@local"
}
requested_oid = input("Enter OID name: ")
print(f"OID Name: {requested_oid}")


if requested_oid in mib:
    print("OID Found!")
    print(mib[requested_oid])
    print(f"Value: {mib[requested_oid]}")
else:
    print("OID Not Found!")