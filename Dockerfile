# Dockerfile for Python 3.12 environment (muliarchuk)
FROM python:3.12-slim

# Set working directory to student's surname
WORKDIR /muliarchuk

# Copy project files
COPY requirements.txt .
COPY translator_package/ ./translator_package/
COPY gtrans4.py .
COPY gtrans3.py .
COPY deeptr.py .
COPY input_text.txt .
COPY config.json .
COPY filetr.py .

# Install dependencies (including googletrans 4.0.x)
RUN pip install --no-cache-dir -r requirements.txt

# Default command
CMD ["/bin/bash"]
