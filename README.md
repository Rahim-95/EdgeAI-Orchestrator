# EdgeAI-Orchestrator

**Workload orchestration and performance monitoring for resource-constrained edge devices.**

## Overview

EdgeAI-Orchestrator is a research-oriented prototype designed to investigate concurrent workload execution, resource contention and performance monitoring on resource-constrained edge devices.

The current implementation uses synthetic CPU workloads representing intrusion detection and anomaly detection services.

## Features

- Concurrent workload execution using Python multiprocessing.
- System-wide CPU and memory monitoring.
- Individual process resource monitoring.
- Execution time measurement.
- Experimental data export in CSV format.

## Current Architecture

```text
Basic Orchestrator
├── Synthetic IDS workload
├── Synthetic anomaly detection workload
└── Resource monitoring
    └── CSV experimental results
```

## Technology Stack

- Python 3.12
- Multiprocessing
- Psutil
- Linux
- Git

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Usage

```bash
python -m src.orchestrator.basic_orchestrator
```

Experimental measurements are exported to `results/resource_monitoring.csv`. Each execution currently overwrites this file.

## Preliminary Experimental Results

Experimental environment:

- Processor: Intel Celeron N3050
- CPU cores: 2
- RAM: approximately 4 GB
- Operating system: Ubuntu 24.04 LTS

| Metric | IDS | Anomaly Detection |
|---|---:|---:|
| Synthetic iterations | 2,500,000 | 5,000,000 |
| Execution time | 0.91 s | 3.58 s |
| Maximum sampled CPU usage | 88.0% | 99.3% |
| Maximum sampled RSS | 10.45 MiB | 10.79 MiB |

- Total orchestration duration: 3.73 s
- Monitoring sleep interval: 0.2 s

Process CPU percentages are relative to one logical CPU. These preliminary measurements represent a single experimental run.

## Current Limitations

The current implementation uses synthetic computational workloads rather than trained AI models.

Execution under standard Linux and Python does not provide hard real-time guarantees.

The reported measurements do not establish worst-case execution-time bounds.
