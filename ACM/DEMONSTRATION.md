
```md
# Proxy Server Demonstration Guide

This document outlines steps to demonstrate the Forward Proxy Server
during evaluation or viva.

---

## Step 1: Launch the Proxy

```bash
python proxy_main.py
Confirm that the server starts and listens on port 8888.

Step 2: Demonstrate HTTP Forwarding
bash
Copy code
curl -x http://127.0.0.1:8888 http://httpbin.org/get
Explain:

Request goes to proxy

Proxy forwards it to the destination

Response is relayed back

Step 3: Demonstrate HTTPS Support
bash
Copy code
curl -x http://127.0.0.1:8888 https://www.google.com
Explain:

CONNECT method usage

Encrypted tunnel

Proxy does not inspect HTTPS data

Step 4: Demonstrate Blocking
Add a domain to blocked_domains.txt:

Copy code
example.com
Test:

bash
Copy code
curl -x http://127.0.0.1:8888 http://example.com
Explain:

Access control logic

403 Forbidden response

Step 5: Show Logs
bash
Copy code
tail -20 logs/proxy.log
Explain:

Logged client address

Destination host

Allowed vs blocked requests

Step 6: Shutdown
Press Ctrl + C.

Explain:

Graceful shutdown

Resource cleanup

End of Demonstration
yaml
Copy code

---
