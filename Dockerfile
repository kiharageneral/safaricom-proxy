FROM python:3.14-slim

WORKDIR /app

# Install V2Ray
RUN apt-get update && apt-get install -y --no-install-recommends wget unzip ca-certificates && \
    wget -q https://github.com/v2fly/v2ray-core/releases/latest/download/v2ray-linux-64.zip && \
    unzip -q v2ray-linux-64.zip -d /tmp/v2ray && \
    install -m 755 /tmp/v2ray/v2ray /usr/local/bin/v2ray && \
    mkdir -p /usr/local/share/v2ray && \
    mv /tmp/v2ray/geoip.dat /tmp/v2ray/geosite.dat /usr/local/share/v2ray/ && \
    rm -rf /tmp/v2ray v2ray-linux-64.zip /var/lib/apt/lists/*

ENV V2RAY_LOCATION_ASSET=/usr/local/share/v2ray

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -r requirements.txt

# Copy the rest of the app
COPY . .

EXPOSE 443

# Run V2Ray first, then Flask
CMD ["sh", "-c", "v2ray run -config config.json & python app.py"]
