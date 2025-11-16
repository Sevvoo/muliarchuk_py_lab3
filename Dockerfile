# Dockerfile for gtrans3.py demonstration (Python 3.12)
FROM python:3.12-slim

WORKDIR /muliarchuk

# Copy project files
COPY requirements.txt .
COPY translator_package/ ./translator_package/
COPY gtrans3.py .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Run the demonstration
CMD ["python", "gtrans3.py"]
