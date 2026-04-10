# Distributed Event Pipeline

## Problem Statement
This project implements a production-style distributed event pipeline for asynchronously processing business events using Kafka-style streaming.

## Architecture
Producer → Broker → Consumer Group → Processor → Retry / DLQ

## How to Run
docker-compose up --build

## API
POST /events

## Tradeoffs
- Uses Redpanda instead of full Kafka
- In-memory idempotency (demo only)
- At-least-once delivery
