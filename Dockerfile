# Use Python 3.14 base image
FROM python:3.14-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y wget unzip && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Download and install V2Ray (v2fly repo, without deprecated v2ctl)
RUN wget -q https://github.com -O /tmp/v2ray.zip && \
    unzip /tmp/v2ray.zip -d /tmp/v2ray && \
    install -m 755 /tmp/v2ray/v2ray /usr/local/bin/v2ray && \
    mkdir -p /usr/local/share/v2ray && \
    cp /tmp/v2ray/*.dat /usr/local/share/v2ray/ && \
    rm -rf /tmp/v2ray /tmp/v2ray.zip

# Copy the rest of the app
COPY . .

# Expose port 8080
EXPOSE 8080

# Run the app
CMD ["python", "app.py"]
