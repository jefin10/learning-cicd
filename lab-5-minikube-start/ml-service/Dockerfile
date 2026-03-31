# Use the official Python image
FROM python:3.13-slim

# Set the working directory
WORKDIR /app

# Install dependencies (only FastAPI and Uvicorn for this random model)
RUN pip install --no-cache-dir fastapi uvicorn pydantic

# Copy the app source code
COPY app.py .

# Expose the application port
EXPOSE 8000

# Run the app using uvicorn
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
