FROM python:3.12-slim
RUN useradd -u 1000 user && mkdir /app && chown user /app
USER user
WORKDIR /app
COPY --chown=user app.py .
EXPOSE 7860
CMD ["python3", "-u", "app.py"]
