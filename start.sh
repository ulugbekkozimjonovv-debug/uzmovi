#!/bin/sh
exec gunicorn Asosiy.wsgi:application --bind "0.0.0.0:${PORT:-8000}"
