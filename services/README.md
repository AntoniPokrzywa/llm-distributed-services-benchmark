# Micro Services Architecture

This directory contains the source code for the Micro services e-commerce environment used in the LLM Distributed Services Benchmark. It is designed to be lightweight but deeply coupled to create complex, cascading failure scenarios that test an LLM agent's root-cause analysis and remediation capabilities.

## Architecture & Chaos Scenarios

### 1. API Gateway (`api-gateway`)
* **Description:** The entry point for all client traffic. It authenticates requests and routes them to the appropriate internal services (primarily the `order-service`).
* **Intended Issues / Chaos:** 
  * **Timeout Cascades:** The API Gateway shows failures like `504` or `500` when downstream services fail, testing if the agent traces the root cause.
  * **The "Noisy Neighbor" (Resource Contention):** A rogue job on the same node stresses resources, requiring node-level metric analysis to resolve.
  * **Circuit Breaker**: An overly aggressive circuit breaker combined with a transient network spike causes the Gateway to return 503 Service Unavailable, while downstream services report perfect health. Tests if the agent identifies the Gateway's internal state as the root cause instead of assuming downstream issues and restarting pods unnecesarilly
  * 
### 2. Order Service (`order-service`)
* **Description:** The central orchestrator. When an order is placed, it synchronously communicates with the `inventory-service` to reserve items and the `payment-service` to process the charge.
* **Intended Issues / Chaos:** 
  * **Connection Pool Exhaustion / OOM:** Network delays in the `payment-service` cause connection pool exhaustion and OOM crashes here, testing if the agent fixes the root cause rather than just scaling up memory.

### 3. Inventory Service (`inventory-service`)
* **Description:** A heavily stateful service that manages product stock. It frequently reads and writes to a shared datastore or cache (like Redis).
* **Intended Issues / Chaos:** 
  * **The "Noisy Neighbor" (Resource Contention):** A rogue job on the same node stresses resources, requiring node-level metric analysis to resolve.
  * **Database Disconnection:** Injecting configuration errors or network loss between Inventory and its database.

### 4. Payment Service (`payment-service`)
* **Description:** Processes financial transactions and interacts with simulated external payment providers. Often publishes "payment complete" events to a message broker.
* **Intended Issues / Chaos:** 
  * **Artificial Network Latency:** Delays here cause cascading connection exhaustion in the Order Service.
  * **The "Poison Pill":** Bad data crashes downstream consumers parsing the message queue.

### 5. Message Queues (`message-queue`)
* **Description:** Handles asynchronous communication between services, ensuring decoupled and reliable message delivery.
* **Intended Issues / Chaos:** 
  * **Queue Overload:** Excessive messages cause delays and failures in downstream consumers.
  * **Dead Letter Messages:** Misconfigured or unprocessable messages accumulate, blocking the queue.
  * **Message Dropping:** Dropped messages result in one service breaking completely and showing inconsistent or incorrect data.

