\# ✨ NOVA AI — Assistant conversationnel intelligent



\## 1. Présentation du projet



\*\*NOVA AI\*\* est une application conversationnelle intelligente développée en Python avec Streamlit et Ollama.



Elle permet à un utilisateur de poser des questions en langage naturel et d'obtenir des réponses générées par un modèle de langage (LLM) exécuté localement sur son ordinateur.



L'objectif du projet est de découvrir et de mettre en pratique l'utilisation des Large Language Models (LLM) à travers une application interactive.



\## 2. Objectifs du projet



\- Comprendre le fonctionnement des modèles de langage (LLM).

\- Utiliser Ollama pour exécuter un modèle d'intelligence artificielle localement.

\- Communiquer avec un modèle à travers une API HTTP.

\- Développer une interface conversationnelle avec Streamlit.

\- Gérer plusieurs conversations et conserver leur historique pendant l'utilisation de l'application.

\- Permettre à l'utilisateur de choisir son modèle LLM.



\## 3. Technologies utilisées



| Technologie | Utilisation |

|---|---|

| Python | Langage de programmation |

| Ollama | Exécution locale des modèles LLM |

| Qwen 2.5 | Modèles d'intelligence artificielle |

| Streamlit | Création de l'interface utilisateur |

| Requests | Communication avec l'API HTTP d'Ollama |



\## 4. Modèles LLM utilisés



Le projet utilise deux modèles de la famille Qwen 2.5 :



\- \*\*qwen2.5:1.5b\*\* : modèle principal, offrant un meilleur niveau de réponse.

\- \*\*qwen2.5:0.5b\*\* : modèle alternatif, plus léger.



L'utilisateur peut sélectionner le modèle souhaité directement depuis la barre latérale de l'application.



\## 5. Fonctionnalités principales



\- Interface conversationnelle moderne.

\- Envoi de questions en langage naturel.

\- Génération de réponses par intelligence artificielle.

\- Choix entre deux modèles LLM.

\- Création de nouvelles conversations.

\- Affichage de l'historique des conversations.

\- Navigation entre les conversations.

\- Réinitialisation d'une conversation sans supprimer les autres.

\- Gestion des erreurs de communication avec Ollama.

\- Utilisation d'un prompt système pour définir le comportement de l'assistant.



\*\*Remarque :\*\* l'historique est conservé pendant la session de l'application. Il n'est pas encore enregistré dans une base de données permanente.



\## 6. Architecture du projet



```text

mini-projet-llm-ollama/

│

├── app.py

├── config.py

├── llm.py

├── requirements.txt

├── README.md

├── .gitignore

│

├── utils/

│   ├── \_\_init\_\_.py

│   └── history.py

│

└── venv/

```



\### Rôle des principaux fichiers



\- \*\*app.py\*\* : gère l'interface Streamlit, les conversations, l'historique et les interactions avec l'utilisateur.

\- \*\*config.py\*\* : contient les paramètres de configuration de l'application.

\- \*\*llm.py\*\* : gère la communication avec Ollama et la génération des réponses.

\- \*\*utils/history.py\*\* : contient les fonctions de création et de gestion des conversations.

\- \*\*requirements.txt\*\* : liste les dépendances Python nécessaires.

\- \*\*README.md\*\* : présente le projet et explique son installation et son utilisation.



\## 7. Installation et configuration



\### Prérequis



Avant de lancer le projet, il faut disposer de :



\- Python 3 installé.

\- Ollama installé sur l'ordinateur.

\- Git (facultatif pour le lancement local).



\### Étape 1 : Télécharger les modèles



Après avoir installé Ollama, ouvrir un terminal et exécuter :



```bash

ollama pull qwen2.5:1.5b

ollama pull qwen2.5:0.5b

```



\### Étape 2 : Vérifier les modèles installés



```bash

ollama list

```



\### Étape 3 : Récupérer le projet



```bash

git clone https://github.com/VOTRE-NOM/mini-projet-llm-ollama.git

```



Remplacer `VOTRE-NOM` par le nom d'utilisateur GitHub correspondant au dépôt.



Accéder au dossier :



```bash

cd mini-projet-llm-ollama

```



\### Étape 4 : Créer un environnement virtuel



```bash

python -m venv venv

```



Activer l'environnement virtuel sous Windows :



```bash

venv\\Scripts\\activate

```



\### Étape 5 : Installer les dépendances



```bash

pip install -r requirements.txt

```



\### Étape 6 : Lancer l'application



Vérifier qu'Ollama est démarré, puis exécuter :



```bash

streamlit run app.py

```



L'application sera accessible dans le navigateur à l'adresse :



http://localhost:8501



\## 8. Fonctionnement de l'application



1\. L'utilisateur ouvre NOVA AI dans son navigateur.

2\. Il saisit une question dans la zone de discussion.

3\. Streamlit transmet les messages à la partie Python.

4\. Le module `llm.py` envoie une requête HTTP à l'API locale d'Ollama.

5\. Le modèle sélectionné génère une réponse.

6\. La réponse est affichée dans l'interface.

7\. Les échanges sont ajoutés à l'historique de la conversation.



\## 9. API utilisée



L'application communique avec l'API locale d'Ollama.



Adresse de l'API :



```text

http://localhost:11434/api/chat

```



Le module `llm.py` utilise la bibliothèque Requests pour envoyer les messages au modèle et récupérer les réponses générées.



\## 10. Auteur



Projet réalisé dans le cadre du mini-projet individuel :



\*\*Développement d'un assistant conversationnel intelligent avec les Large Language Models (LLM) et Ollama.\*\*



Nom de l'application : \*\*NOVA AI\*\*



\## 11. Améliorations possibles



Plusieurs fonctionnalités pourront être ajoutées dans de futures versions :



\- Sauvegarde permanente des conversations avec SQLite.

\- Génération progressive des réponses (streaming).

\- Exportation des conversations en PDF ou TXT.

\- Réglage de la température du modèle.

\- Statistiques d'utilisation.

\- Intégration d'un système de recherche documentaire (RAG).



\---



\*\*NOVA AI — Votre assistant conversationnel intelligent.\*\*

