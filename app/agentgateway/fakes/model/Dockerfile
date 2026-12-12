FROM python:3.12-slim
RUN useradd -u 10001 -m bench
WORKDIR /app
COPY model/fake_model.py /app/
COPY common/ /app/common/
USER bench
EXPOSE 9000
CMD ["python", "-u", "/app/fake_model.py"]
