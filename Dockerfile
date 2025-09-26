FROM python:3.11

WORKDIR /app

COPY ./src /app/
RUN pip install -r /app/requirements.txt

EXPOSE 5000

CMD ["python", "/app/appli.py"]

