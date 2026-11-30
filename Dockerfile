# Use Python 3.14 base image
FROM python:3.14-slim

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -r requirements.txt

# Copy V2Ray binary and geoip/geosite data directly from the official image
COPY --from=v2fly/v2fly-core:latest /usr/bin/v2ray /usr/local/bin/v2ray
COPY --from=v2fly/v2fly-core:latest /usr/local/share/v2ray/ /usr/local/share/v2ray/

# Copy the rest of the app
COPY . .

# Expose port 8080
EXPOSE 8080

# Run the app
CMD ["python", "app.py"]
