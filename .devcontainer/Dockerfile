FROM python:3.11-slim

# Avoid interactive prompts during package installation
ENV DEBIAN_FRONTEND=noninteractive

# Install necessary system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory
WORKDIR /workspace

# Optional: Copy existing requirements.txt if you have one
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# Keep the container running
CMD ["bash"]