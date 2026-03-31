# Use the official Node.js image
FROM node:18-alpine

# Create the app directory
WORKDIR /app

# Copy the app description and dependencies
# Even if empty, it's good practice
COPY ./package.json .

# Install dependencies (none for this example)
# RUN npm install

# Copy the app source code
COPY ./index.js .

# Expose the application port
EXPOSE 3000

# Start the application
CMD ["node", "index.js"]
