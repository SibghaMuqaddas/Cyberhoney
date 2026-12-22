Local TCP Honeypot Demo

A beginner Python project that listens on this computer only, prints the source IP and port of each connection, and saves those connection details with a timestamp in `connections.csv`. It does not ask for or store passwords and does not slow down or affect the connecting device.

## Run

```powershell
python honeypot.py
```

Leave it running, then open a second PowerShell window and test locally:

```powershell
Test-NetConnection 127.0.0.1 -Port 9001
```

The honeypot terminal should show a connection, and `connections.csv` should be created beside the script. A local test shows `127.0.0.1`, because the connection came from the same computer. Press Ctrl+C to stop.

## Safety and limits

The script binds to `127.0.0.1`, so other devices cannot connect to it. Source IP is only the network address visible to this computer; it does not identify a person and can represent a router, VPN, or shared network. Use only in an authorized lab. Do not change the listening address to expose a honeypot to a network unless you have permission and supervision.