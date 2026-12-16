FROM python:3.12-slim
RUN useradd -m -u 1000 user
USER user
WORKDIR /home/user/app
COPY --chown=user app.py .
EXPOSE 7860
CMD ["python3", "-u", "app.py"]
