# Build
FROM node:alpine AS build

WORKDIR /app
COPY ./package*.json ./
RUN npm i
COPY . .
RUN npm run build

# Host
FROM nginx AS final

ARG MODE
WORKDIR /
COPY --from=build /app/dist /var/www/html
COPY default.conf /etc/nginx/conf.d/default.conf
EXPOSE 80