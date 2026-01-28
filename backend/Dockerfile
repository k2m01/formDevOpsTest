#Image de base Python
FROM python:3.13-slim

#Dossier de travail dans le conteneur
WORKDIR /app

#copier les fichiers
COPY . .

#Installer les dépendances
RUN pip install fastapi uvicorn

#Exposer le port
EXPOSE 8000

#Commande de demarrage
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
