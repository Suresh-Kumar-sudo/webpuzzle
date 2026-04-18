FROM nginx:alpine

# Copy frontend build files
COPY . /usr/share/nginx/html/

# Create non-root user and fix permissions
RUN adduser -D appuser && \
    mkdir -p /var/cache/nginx /var/run /var/log/nginx /run && \
    chown -R appuser:appuser \
        /var/cache/nginx \
        /var/run \
        /var/log/nginx \
        /usr/share/nginx/html \
        /run

# Run as non-root user
USER appuser

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]