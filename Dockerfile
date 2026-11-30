FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends wget unzip ca-certificates && \
    wget -q https://github.com/v2fly/v2ray-core/releases/latest/download/v2ray-linux-64.zip && \
    unzip -q v2ray-linux-64.zip -d /tmp/v2ray && \
    install -m 755 /tmp/v2ray/v2ray /usr/local/bin/v2ray && \
    mkdir -p /usr/local/share/v2ray && \
    mv /tmp/v2ray/geoip.dat /tmp/v2ray/geosite.dat /usr/local/share/v2ray/ && \
    rm -rf /tmp/v2ray v2ray-linux-64.zip /var/lib/apt/lists/*

ENV V2RAY_LOCATION_ASSET=/usr/local/share/v2ray

COPY . .
RUN chmod +x start.sh

EXPOSE 10000
CMD ["./start.sh"]
