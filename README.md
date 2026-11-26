
# SNMP Network Monitor

A Python-based SNMP Network Monitoring application developed for the ITT440 Network Programming individual assignment.

## Project Structure

- Agent: Handles incoming SNMP requests and returns information.
- Manager: Sends requests to the Agent and displays responses.
- Testing: Contains testing scripts and utilities.

## Protocol

- Protocol: UDP
- Port: 161 (custom implementation)
- Communication: Manager-Agent
- Query method: OID lookup

## Features

- Manager-Agent communication
- OID-based queries
- MIB data lookup
- Valid OID response
- Invalid OID error handling

## Requirements

- Python 3.x

## How to Run

1. Start the Agent.
2. Run the Manager in a separate terminal.
3. Enter an OID to query the Agent.
4. View the response.

## Author

Your Name

ITT440 Network Programming
