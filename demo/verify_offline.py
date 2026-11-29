"""Run inside the gateway while all preparation containers are removed."""
import json
import socket
import urllib.request

with urllib.request.urlopen('http://localhost:8000/health', timeout=10) as r:
    health = json.load(r)
assert health['ready'], health
for target in [('1.1.1.1', 443), ('8.8.8.8', 53)]:
    try:
        with socket.create_connection(target, timeout=3):
            raise SystemExit(f'FAIL: outbound TCP reached {target}')
    except OSError:
        print(f'Blocked tested outbound TCP destination: {target}')
print('Local model available:', health['model'], health['digest'])
print('These probes supplement network inspection; they do not prove every possible egress path.')
