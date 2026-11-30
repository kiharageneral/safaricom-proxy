FROM python:3.14-slim

WORKDIR /app

# Install V2Ray
RUN apt-get update && apt-get install -y wget unzip && \
    wget https://github.com/v2fly/v2ray-core/releases/latest/download/v2ray-linux-64.zip && \
    unzip v2ray-linux-64.zip && \
    mv v2ray v2ctl /usr/local/bin/ && \
    rm v2ray-linux-64.zip

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -r requirements.txt

# Copy the rest of the app
COPY . .

# Expose port 443 for HTTPS
EXPOSE 443

# Run V2Ray first, then Flask
CMD ["sh", "-c", "v2ray run -config config.json & python app.py"]
