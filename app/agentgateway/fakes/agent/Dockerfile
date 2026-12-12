FROM python:3.12-slim
RUN useradd -u 10001 -m bench
WORKDIR /app
COPY agent/fake_agent.py /app/
COPY common/ /app/common/
USER bench
EXPOSE 9999
CMD ["python", "-u", "/app/fake_agent.py"]
