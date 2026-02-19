# Step 1: Start from an official Python image.
# python:3.12-slim is a minimal Linux + Python installation (~150MB).
# We use 3.12 (not 3.14) because some libraries don't have prebuilt
# packages for the newest Python yet. Docker isolates this — the Python
# version inside the container is independent of your host machine.
FROM python:3.12-slim

# Step 2: Set the working directory inside the container.
# All subsequent COPY and RUN commands happen relative to /app.
WORKDIR /app

# Step 3: Copy ONLY requirements.txt first.
# This layer is cached — if requirements.txt hasn't changed,
# Docker skips Step 4 entirely on rebuilds. Big time saver.
COPY requirements.txt .

# Step 4: Install Python dependencies.
# --no-cache-dir keeps the image smaller (no pip cache stored).
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy the rest of the backend code.
# This happens AFTER pip install so code changes don't bust the cache.
COPY . .

# Step 6: The command that runs when the container starts.
# - "uvicorn" is the web server
# - "app.main:app" means "in the app package, in main.py, use the 'app' object"
# - "--host 0.0.0.0" means "accept connections from outside the container"
#   (without this, the server only listens for connections from inside)
# - "--port 8000" is the port number
# - "--reload" means "restart when code changes" (development convenience)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
