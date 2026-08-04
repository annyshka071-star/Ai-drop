FROM node:20-alpine AS web
WORKDIR /app
COPY package.json package-lock.json* ./
COPY apps/web/package.json apps/web/package.json
RUN npm install
COPY apps/web apps/web
RUN npm run build -w apps/web
CMD ["npm","run","start","-w","apps/web"]
