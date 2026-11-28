# Use the official Playwright image (browsers + OS dependencies already installed).
# The tag must match the @playwright/test version in package.json (1.65.0).
FROM mcr.microsoft.com/playwright:v1.65.0-noble

# Create app directory
WORKDIR /app

# Copy package files first (Docker caches this layer) and install dependencies
COPY package*.json ./
RUN npm ci

# Copy the rest of the project (pages, tests, testdata, config ...)
COPY . .

# Run all UI + API tests when the container starts
CMD ["npx", "playwright", "test"]
