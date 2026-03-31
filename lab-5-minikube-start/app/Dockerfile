# Use a lightweight Node.js base image
FROM node:18-alpine

# Set the working directory
WORKDIR /app

# Copy the app source code
COPY index.js .

# Expose the application port
EXPOSE 3000

# Run the app
CMD ["node", "index.js"]
