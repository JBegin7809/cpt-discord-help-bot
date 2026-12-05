FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install required Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create a non-root application user
RUN groupadd --gid 10001 appuser && \
    useradd --uid 10001 --gid appuser \
    --no-create-home --shell /usr/sbin/nologin appuser

# Copy only the application files required at runtime
COPY bot.py ollama_client.py ./

# Run the application without root privileges
USER appuser

# Start the Discord bot
CMD ["python", "bot.py"]