"""Gunicorn configuration.

Tuning notes and the reasoning behind worker counts:
https://django-deployment.com/optimize
"""
import multiprocessing
import os

# Bind to the Unix socket shared with Nginx.
bind = os.environ.get("GUNICORN_BIND", "unix:/run/gunicorn/gunicorn.sock")

# A common starting point is (2 x CPU cores) + 1. Tune for your workload.
workers = int(os.environ.get("GUNICORN_WORKERS", multiprocessing.cpu_count() * 2 + 1))
threads = int(os.environ.get("GUNICORN_THREADS", 2))

timeout = int(os.environ.get("GUNICORN_TIMEOUT", 30))
graceful_timeout = 30
keepalive = 5

# Recycle workers periodically to bound memory growth.
max_requests = 1000
max_requests_jitter = 100

accesslog = "-"
errorlog = "-"
loglevel = os.environ.get("GUNICORN_LOG_LEVEL", "info")
