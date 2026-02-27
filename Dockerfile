# Download & install python 3
FROM python:3.14-slim

# Create a virtual environment
RUN python -m venv /opt/.venv
ENV PATH=/opt/.venv/bin:$PATH

# Upgrade pip
RUN pip install --upgrade pip

# Set Python environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install OS dependencies
RUN apt-get update && apt-get install -y \
    libpq-dev \
    libjpeg-dev \
    libcairo2 \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# App directory
RUN mkdir -p /code
WORKDIR /code

# Copy requirements BEFORE copying code (better caching)
COPY requirements.txt /tmp/requirements.txt

# Install Python deps
RUN pip install -r /tmp/requirements.txt

# Copy the actual project
COPY ./app /code


# Cleanup
RUN apt-get remove --purge -y \
    && apt-get autoremove -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

