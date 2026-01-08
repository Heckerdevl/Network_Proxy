# Comprehensive Testing Guide – Forward Proxy Server

This document describes how to manually test the Forward Proxy Server using
standard command-line tools. No web interface or automated test scripts are used.

---

## 1. Testing Environment

### Requirements
- Python 3.6 or higher
- Internet connection
- Command-line tools:
  - `curl`
  - `netcat` (optional, for malformed requests)

---

## 2. Starting the Proxy Server

Start the proxy from the project root:

```bash
python proxy_main.py
Expected output:

nginx
Copy code
Proxy running on 127.0.0.1:8888
The proxy must remain running while tests are executed.

3. Test Case 1: Basic HTTP Request Forwarding
Objective
Verify that HTTP requests are correctly forwarded to destination servers.

Command
bash
Copy code
curl -x http://127.0.0.1:8888 http://httpbin.org/get
Expected Result
HTTP status code: 200 OK

JSON response from httpbin.org

Log entry marked as ALLOW

4. Test Case 2: HTTPS CONNECT Tunneling
Objective
Verify support for HTTPS connections using the CONNECT method.

Command
bash
Copy code
curl -x http://127.0.0.1:8888 https://www.google.com
Expected Result
HTML content returned

No SSL or certificate errors

CONNECT request logged as allowed

5. Test Case 3: Domain Blocking
Objective
Ensure blocked domains are denied access.

Steps
Open config/blocked_domains.txt

Add:

Copy code
example.com
Save the file

Command
bash
Copy code
curl -x http://127.0.0.1:8888 http://example.com
Expected Result
HTTP status: 403 Forbidden

Response body contains Access Denied

Log entry marked as BLOCK

6. Test Case 4: Wildcard Domain Blocking
Objective
Verify wildcard domain filtering.

Configuration
Add the following line to blocked_domains.txt:

Copy code
*.example.com
Command
bash
Copy code
curl -x http://127.0.0.1:8888 http://sub.example.com
Expected Result
Request blocked

HTTP 403 returned

7. Test Case 5: IP Address Blocking
Objective
Verify blocking based on IP address.

Steps
Resolve IP of a test domain:

bash
Copy code
nslookup httpbin.org
Add the IP to blocked_domains.txt

Expected Result
Requests to that IP are blocked

Proxy returns HTTP 403

8. Test Case 6: Concurrent Requests
Objective
Verify handling of multiple clients simultaneously.

Command
bash
Copy code
for i in {1..5}; do
  curl -x http://127.0.0.1:8888 http://httpbin.org/get &
done
wait
Expected Result
All requests complete successfully

No crashes or connection refusals

Logs show multiple entries with close timestamps

9. Test Case 7: Malformed Request Handling
Objective
Ensure proxy does not crash on invalid input.

Command (optional)
bash
Copy code
echo -e "INVALID REQUEST\r\n\r\n" | nc 127.0.0.1 8888
Expected Result
Connection closed gracefully

Error logged

Proxy continues running

10. Test Case 8: Logging Verification
Objective
Verify logging behavior.

Command
bash
Copy code
tail -f logs/proxy.log
Expected Log Data
Timestamp

Client address

Destination host

Request line

Action (ALLOW / BLOCK)

Response size (if allowed)

11. Test Case 9: Graceful Shutdown
Objective
Verify clean termination.

Action
Press Ctrl + C in the proxy terminal.

Expected Result
Server exits without errors

No hanging threads

Shutdown message logged

12. Conclusion
All proxy functionalities are validated using manual testing.
The server meets requirements for request forwarding, filtering,
concurrency, logging, and robustness.

yaml
Copy code

---