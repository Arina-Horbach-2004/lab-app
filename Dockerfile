FROM python:3.13-slim
WORKDIR /app
COPY app.py .
USER 1000
EXPOSE 3000
CMD ["python", "app.py"]
