FROM python:3.13-slim AS build

WORKDIR /app

COPY requirements.txt .

RUN python -m pip install --upgrade pip wheel && \
    pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt

FROM python:3.13-slim 

WORKDIR /app

COPY --from=build /wheels /wheels

COPY requirements.txt .

RUN pip install --no-cache-dir --no-index --find-links /wheels -r requirements.txt

COPY . .

EXPOSE 5009

CMD ["python", "app.py"]