# Frontend image for the Restaurant POS & KDS React + Vite app.
FROM node:22-alpine

WORKDIR /app

# Install Node dependencies first to leverage Docker layer caching.
COPY package.json package-lock.json ./
RUN npm ci

# Copy frontend source files.
COPY . .

EXPOSE 5173

# Bind to 0.0.0.0 so the Vite server is reachable from the host browser.
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", "5173"]
