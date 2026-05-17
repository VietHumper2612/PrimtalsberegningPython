# Brug officiel Python image
FROM python:3.13

# Arbejdsmappe inde i containeren
WORKDIR /app

# Kopier source code
COPY main.py .

# Kør programmet
CMD ["python", "main.py"]


