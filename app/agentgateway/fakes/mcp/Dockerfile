FROM python:3.12-slim
RUN useradd -u 10001 -m bench
WORKDIR /app
COPY mcp/fake_mcp.py /app/
COPY common/ /app/common/
USER bench
EXPOSE 3005
CMD ["python", "-u", "/app/fake_mcp.py"]
