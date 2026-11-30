# Use Python 3.14 base image
FROM python:3.14-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y wget unzip && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Download and install V2Ray
RUN wget https://github.com/v2ray/v2ray-core/releases/download/v5.13.0/v2ray-linux-64.zip -O /tmp/v2ray.zip
RUN unzip /tmp/v2ray.zip -d /tmp/v2ray
RUN cp /tmp/v2ray/v2ray /usr/local/bin/
RUN cp /tmp/v2ray/v2ctl /usr/local/bin/
RUN rm -rf /tmp/v2ray*

# Copy the rest of the app
COPY . .

# Expose port 8080
EXPOSE 8080

# Run the app
CMD ["python", "app.py"]
