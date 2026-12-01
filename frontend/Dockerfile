FROM node:22-alpine
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --verbose
COPY . .
CMD ["npm","run","dev"]