#!/bin/bash

set -x
set -e

./run_python.sh -m uvicorn src.main:app --host 0.0.0.0 --port 10000
