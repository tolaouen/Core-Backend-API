FROM python:3.14-slim

# Create virtual environment
RUN python -m venv /opt/.venv
ENV PATH="/opt/.venv/bin:$PATH"

# Upgrade pip
RUN pip install --upgrade pip

# Python settings
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install OS dependencies
RUN apt-get update && apt-get install -y \
    libpq-dev \
    libjpeg-dev \
    libcairo2 \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /code

# Copy only requirements first (better caching 🚀)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy rest of project
COPY . .

# Expose port (optional but good practice)
EXPOSE 8000

# Production command (Railway compatible)
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
