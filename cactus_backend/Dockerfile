FROM python:3.12.12-alpine3.23

USER root

RUN apk add --no-cache build-base libffi-dev \
&& pip install pipenv \
&& apk del build-base libffi-dev \
&& rm -rf /var/cache/apk/*



WORKDIR /app



COPY ./Pipfile .

EXPOSE 5000

RUN pipenv install
#CMD ["pipenv", "run", "flask", "run", "--host=0.0.0.0", "--port=5000"]


EXPOSE 8000

# Comando para ejecutar FastAPI
CMD ["pipenv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]