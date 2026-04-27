# llm-distributed-services-benchmark
Framework for benchmarking frontier LLMs on distributed services architecture

Current benchmarks for LLM failure remediation lack cross session memory and do not reflect real world scenarios where agents update their operational memory by themselves...

# Services

Whole application will be based on 4 services that are:
* API Gateway
* Order Service
* Inventory Service
* Payment Service

```bash
bash scripts/build-images.sh
docker images
```
