#Image Node.js officielle
FROM node:24-alpine

#Dossier de travail dans le conteneur
WORKDIR /app

#copier les fichiers de dependances
COPY package*.json ./

#Installer les dépendances
RUN npm install

#copier le reste des fichiers
COPY . .

#Exposer le port
EXPOSE 3000

#Commande de demarrage
CMD ["npm", "start"]