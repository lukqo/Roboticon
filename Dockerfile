FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive

# System deps required for OpenCV / MediaPipe and media handling
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       build-essential \
       ffmpeg \
       libgl1 \
       libglib2.0-0 \
       libsm6 \
       libxrender1 \
       libxext6 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt /app/

RUN pip install --upgrade pip \
 && pip install --no-cache-dir -r requirements.txt

COPY . /app

# Default command: run main app
CMD ["python", "main.py"]