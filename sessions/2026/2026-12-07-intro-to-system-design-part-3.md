# Session #005 — System Design (Part 3)

## Objective

Contue System Design for Beginners (2026) course. I want to understand the basics of system design and how to approach designing scalable systems.

## Activities

- [Lab: Two Containers Behind a Load Balancer](https://app.kodekloud.com/learn/course/youtube-labs-system-design-for-beginners/overview)

## What I learned

What did I understand?

- Load Balancer: Health Checks and Distribution
- Stateless vs. Stateful
- Interview Byte 4
- Free Lab 1 - Load balancer

## Experiments / Implementation

What did I build, test, or investigate?

- Started the lab on KodeKloud to set up two containers behind a load balancer.

## Problems encountered

What needs further investigation?

- forgot some docker commands
- Also did not know how to configure the load balancer properly to distribute traffic between the two containers.
-

```config
http {
    upstream photoapp {
        server app1:80;
        server app2:80;
    }

    server {
        listen 80;
        location / {
            proxy_pass http://photoapp;
        }
    }
}
```

## References

- [System Design for Beginners (2026)](https://www.youtube.com/watch?v=SE2KF-vxvS0)
- [Lab: Two Containers Behind a Load Balancer](https://app.kodekloud.com/learn/course/youtube-labs-system-design-for-beginners/overview)

## Outcome

What did I accomplish?

N/A

## Notes

### 1. Load Balancer: Health Checks and Distribution

#### What is a Load Balancer?

A **Load Balancer** distributes incoming network requests across multiple backend servers instead of sending all traffic to a single server.

Its main objectives are:

- **Availability:** Keep the application accessible when a server fails.
- **Scalability:** Distribute traffic across multiple servers.
- **Performance:** Prevent individual servers from becoming overloaded.
- **Fault tolerance:** Stop sending requests to unhealthy servers.

#### Basic Architecture

Instead of:

\`\`\`text
1000 Requests
|
v
Server 1
\`\`\`

We use:

\`\`\`text
1000 Requests
|
v
Load Balancer
/ | \\
v v v
Server 1 Server 2 Server 3
\`\`\`

The load balancer decides which backend server should handle each request.

#### How Does a Load Balancer Know if a Server Is Healthy?

A load balancer uses **Health Checks** to determine whether backend servers are available.

There are two common approaches:

**1. Active Health Checks**

The load balancer periodically sends requests to backend servers.

Example:

\`\`\`text
Load Balancer
|
| GET /health
v
Server 1
|
v
HTTP 200 OK

Status: HEALTHY
\`\`\`

If a server stops responding or returns an unhealthy status, the load balancer marks it as unhealthy.

**2. Passive Health Checks**

The load balancer observes actual requests and responses.

For example:

- Repeated connection failures.
- Request timeouts.
- Failed responses.

After detecting enough failures, it temporarily stops routing traffic to that server.

#### What Happens When a Server Becomes Unhealthy?

Example: We have 3 backend servers.

Initially:

\`\`\`text
Load Balancer
/ | \\
v v v
Server 1 Server 2 Server 3

            HEALTHY HEALTHY HEALTHY

\`\`\`

Server 2 suddenly crashes:

\`\`\`text
Load Balancer
/ | \\
v x v
Server 1 Server 2 Server 3

            HEALTHY FAILED  HEALTHY

\`\`\`

The load balancer stops sending new requests to Server 2.

Traffic is distributed between Server 1 and Server 3.

**Important:** Health checks do not necessarily detect every application-level problem. A server can respond to `/health` while an important dependency, such as its database, is unavailable.

---

### 2. Load Balancing Algorithms

A load balancer needs a strategy to decide which server receives the next request.

#### 2.1 Round Robin

Requests are distributed sequentially across available servers.

Example: 3 servers and 6 requests.

\`\`\`text
Request 1 ---> Server 1
Request 2 ---> Server 2
Request 3 ---> Server 3
Request 4 ---> Server 1
Request 5 ---> Server 2
Request 6 ---> Server 3
\`\`\`

**Advantages:**

- Simple to implement.
- Distributes requests evenly when requests have similar workloads.

**Disadvantages:**

- Does not consider server workload.
- A server handling expensive requests may become overloaded.

#### 2.2 Least Connections

The load balancer sends the next request to the server with the fewest active connections.

Example:

\`\`\`text
Server 1: 10 active connections
Server 2: 3 active connections
Server 3: 7 active connections

Next request ---> Server 2
\`\`\`

**Advantages:**

- Considers the current number of active connections.
- Useful when requests have different processing times.

**Disadvantages:**

- Requires tracking active connections.
- Connection count does not always represent actual CPU or memory usage.

#### 2.3 Random

The load balancer randomly selects an available backend server.

**Advantages:**

- Simple selection strategy.
- Does not require sequential distribution.

**Disadvantages:**

- Distribution may be uneven, especially with a small number of requests.

#### Comparison

| Algorithm         | Selection strategy        | Best suited for             |
| ----------------- | ------------------------- | --------------------------- |
| Round Robin       | Next server in sequence   | Similar workloads           |
| Least Connections | Fewest active connections | Different request durations |
| Random            | Random available server   | Simple distribution         |

---

### 3. Stateless vs. Stateful Applications

#### What Does Stateless Mean?

A **stateless application** does not store information about a client's previous requests inside the application server's local memory.

Every request contains the information necessary to process it, or the server retrieves the required information from an external storage system.

Example:

\`\`\`text
Request 1 ---> Server 1
Request 2 ---> Server 2
Request 3 ---> Server 3
\`\`\`

Any healthy server can process the next request.

**Advantages:**

- Easier horizontal scaling.
- Requests can be distributed across any available server.
- Servers can be replaced without losing application session data.
- Better fault tolerance.

#### What Does Stateful Mean?

A **stateful application** maintains information about a client or ongoing operation locally on a particular server.

Example:

\`\`\`text
Client
|
v
Server 1
|
+-- Session stored in local memory
\`\`\`

If the next request reaches Server 2, it might not know anything about the session created on Server 1.

#### Example: Random Logouts with 5 Servers

Imagine an application running on 5 backend servers.

A user logs in through Server 1.

\`\`\`text
Login Request
|
v
Server 1
|
v
Session stored locally
\`\`\`

The next request is routed to Server 3.

\`\`\`text
Next Request
|
v
Server 3
|
v
Session not found!
|
v
User appears logged out
\`\`\`

This can cause random logouts.

**Why?**

The user's session exists in Server 1's memory, but Server 3 cannot access it.

#### How Can We Solve This?

**Solution 1: Shared Session Storage**

Store sessions in a shared external system such as Redis.

\`\`\`text
Load Balancer
/ | \\
v v v
Server 1 Server 2 Server 3
\\ | /
\\ | /
Redis
Shared Sessions
\`\`\`

All backend servers access the same session storage.

**Solution 2: Stateless Authentication**

Use tokens such as JWT.

After authentication, the client sends its token with subsequent requests.

\`\`\`text
Client
|
| Authorization: Bearer <token>
v
Load Balancer
|
+----> Server 1
|
+----> Server 2
|
+----> Server 3
\`\`\`

Each server can validate the token without depending on a session stored in another server's local memory.

**Important:** Stateless authentication does not mean the entire application has no state. Business data, refresh tokens, and revocation information may still be stored in databases or shared storage.

#### Stateful vs. Stateless Examples

| Stateful tasks                        | Stateless tasks                       |
| ------------------------------------- | ------------------------------------- |
| Multiplayer game session              | Image resizing                        |
| Shopping cart stored in server memory | Sending a notification                |
| Live collaborative editing session    | Generating a PDF                      |
| Server-side user session              | Calculating a tax amount              |
| Long-running connection               | Processing an independent API request |

**Remember:**

- Stateful = Depends on previously stored session or operation state.
- Stateless = Each request can be processed independently using its available data and shared resources.

---

### 4. The Whole Request Path

Understanding how a request travels through a distributed application is fundamental to system design.

#### Step 1: DNS Resolution

The user enters a domain name:

\`\`\`text
https://photoapp.com
\`\`\`

DNS (Domain Name System) translates the domain name into an IP address.

\`\`\`text
photoapp.com
|
v
DNS
|
v
IP Address
\`\`\`

#### Step 2: Client Sends a Request

The browser sends an HTTP/HTTPS request to the application infrastructure.

Example:

\`\`\`http
GET /api/photos
Host: photoapp.com
\`\`\`

#### Step 3: Load Balancer Receives the Request

The load balancer receives incoming traffic and selects a healthy backend server.

It considers:

- Server health.
- Configured distribution algorithm.
- Available backend servers.

#### Step 4: Backend Server Processes the Request

The selected server executes the application logic.

For example:

- Validate the request.
- Authenticate the user.
- Execute business logic.
- Retrieve or modify data.

### Step 5: Database Interaction

If necessary, the backend communicates with the database.

\`\`\`text
Backend Server
|
| SQL Query
v
Database
|
| Query Result
v
Backend Server
\`\`\`

#### Step 6: Response Travels Back

The backend generates an HTTP response.

The response travels back through the load balancer to the client.

\`\`\`text
Client
^
|
Load Balancer
^
|
Backend Server
^
|
Database
\`\`\`

The browser receives the response and displays the result.

**Important:** The response does not necessarily need to travel through the database. The database is only involved when the application needs to read or modify stored data.

---

### 5. Nginx Load Balancer Lab

#### Objective

Configure Nginx to distribute incoming requests between two backend containers.

#### Architecture

\`\`\`text
Client
|
v
Nginx (Port 80)
/ \\
v v
App1:80 App2:80
\`\`\`

#### Nginx Configuration

File: `nginx.conf`

\`\`\`nginx
http {
upstream photoapp {
server app1:80;
server app2:80;
}

    server {
        listen 80;

        location / {
            proxy_pass http://photoapp;
        }
    }

}
\`\`\`

#### Understanding the Configuration

**1. upstream**

Defines a group of backend servers.

\`\`\`nginx
upstream photoapp {
server app1:80;
server app2:80;
}
\`\`\`

- `photoapp` is the upstream group name.
- `app1:80` is the first backend.
- `app2:80` is the second backend.

**2. listen**

\`\`\`nginx
listen 80;
\`\`\`

Nginx listens for incoming HTTP connections on port 80.

**3. location**

\`\`\`nginx
location / {
proxy_pass http://photoapp;
}
\`\`\`

Incoming requests are forwarded to the upstream group named `photoapp`.

**4. Default Algorithm**

Nginx uses Round Robin by default when distributing requests across upstream servers.

#### Useful Nginx Commands

Check configuration:

\`\`\`bash
nginx -t
\`\`\`

Reload configuration:

\`\`\`bash
nginx -s reload
\`\`\`

View running containers:

\`\`\`bash
docker ps
\`\`\`

View container logs:

\`\`\`bash
docker logs <container_name>
\`\`\`

**Note:** The basic configuration above demonstrates reverse proxying and round-robin distribution. It does not configure explicit active health checks.

---

### 6. Interview Questions — Practice

#### Q1. You receive 100 requests and have 10 backend servers. How would you distribute the requests?

Using Round Robin:

\`\`\`text
100 Requests / 10 Servers = 10 Requests per Server
\`\`\`

Each server receives approximately 10 requests.

However, this assumes:

- All servers are healthy.
- All servers have equivalent capacity.
- Requests have similar processing costs.

The actual distribution may differ depending on the algorithm and workload.

#### Q2. How does a load balancer know whether a server is healthy?

Through health checks.

It can periodically send requests to an endpoint such as:

\`\`\`http
GET /health
\`\`\`

If the server responds successfully and satisfies the health-check criteria, it remains available.

Otherwise, it can be removed from the pool until it recovers.

### Q3. How does a load balancer choose a backend server?

It uses a configured load-balancing algorithm.

Examples:

- Round Robin.
- Least Connections.
- Random.

The selection is made among eligible backend servers.

#### Q4. You have 5 servers, but users experience random logouts. What could be the problem?

A possible problem is that user sessions are stored locally on individual servers.

A user authenticates on Server 1, but their next request reaches Server 3.

Server 3 cannot find the session.

Possible solutions:

- Store sessions in shared Redis storage.
- Use stateless authentication with JWT.
- Configure session persistence (sticky sessions) when appropriate.

Sticky sessions route a client to the same backend, but they do not solve the underlying shared-state problem and can reduce flexibility.

#### Q5. Give examples of stateless and stateful tasks.

**Stateless:**

- Resizing an uploaded image.
- Generating a PDF from provided data.
- Calculating a mathematical result.

**Stateful:**

- Maintaining a multiplayer game session.
- Keeping a shopping cart in local server memory.
- Maintaining an interactive session on a particular server.

---

### 7. Key Takeaways

- A load balancer distributes incoming requests across backend servers.
- Health checks help identify unavailable or unhealthy servers.
- Round Robin distributes requests sequentially.
- Least Connections selects the server with the fewest active connections.
- Random selects an available server randomly.
- Stateless applications are easier to scale horizontally.
- Stateful applications depend on previously maintained state.
- Redis can provide shared session storage.
- JWT can enable stateless authentication.
- DNS translates domain names into IP addresses.
- Nginx can act as a reverse proxy and load balancer.
- Every request follows a path through the application infrastructure, and the response travels back to the client.

### 8. Quick Recall

Try answering these without looking at the notes:

1. What problem does a load balancer solve?
2. What is the difference between Round Robin and Least Connections?
3. How does a load balancer detect an unhealthy server?
4. What happens if one backend server crashes?
5. Why can a stateful application cause random logouts?
6. How does Redis help with shared sessions?
7. Why is a stateless application easier to scale?
8. What is the role of DNS?
9. What is the difference between a reverse proxy and a load balancer?
10. What happens between the moment a user enters a URL and receives an HTTP response?

## Next exploration

What might I work on next?

- Finish watching the video and take notes on the key concepts of system design.
- Finish the lab on KodeKloud to set up two containers behind a load balancer.
