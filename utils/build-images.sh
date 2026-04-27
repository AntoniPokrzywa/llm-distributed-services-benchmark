#!/bin/bash
set -euo pipefail

ROOT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
SERVICES=(api-gateway order-service inventory-service payment-service)

for service in "${SERVICES[@]}"; do
  docker build -t "${service}:local" "${ROOT_DIR}/services/${service}"
done
