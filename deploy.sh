#!/bin/bash
echo "Setting up environment..."
pip install pytorch fastapi uvicorn

echo "Preparing model yolov8v ..."
# TODO: add real model download/prepare here

echo "Starting service with FastAPI..."
uvicorn app:app --host 0.0.0.0 --port 8000