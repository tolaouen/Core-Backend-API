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

# Copy project
COPY . /code

# Install Python dependencies
RUN pip install -r requirements.txt

# # Start FastAPI for docker
# CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

# Railway setup
# CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port $PORT"]

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

