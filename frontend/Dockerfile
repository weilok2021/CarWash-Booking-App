# Start from an official Node.js image.
# "alpine" is a tiny Linux distribution — keeps the image small.
FROM node:22-alpine

WORKDIR /app

# Copy package files first (same layer caching trick as the backend).
# If package.json hasn't changed, Docker skips "npm install" on rebuild.
COPY package.json package-lock.json ./

RUN npm install

# Copy the rest of the frontend code
COPY . .

# Start the Vite dev server.
# "--host" makes it accessible from outside the container
# (same reason as "--host 0.0.0.0" in the backend Dockerfile).
CMD ["npm", "run", "dev", "--", "--host"]
