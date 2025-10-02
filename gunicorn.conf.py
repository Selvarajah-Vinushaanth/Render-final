import os

# Bind to the port provided by Render
bind = f"0.0.0.0:{os.environ.get('PORT', 8000)}"

# Worker configuration
workers = 1  # Start with 1 worker, can increase based on your Render plan
worker_class = "uvicorn.workers.UvicornWorker"

# Timeout configuration
timeout = 120
keepalive = 2

# Logging
accesslog = "-"
errorlog = "-"
loglevel = "info"

# Security
limit_request_line = 4094
limit_request_fields = 100
limit_request_field_size = 8190