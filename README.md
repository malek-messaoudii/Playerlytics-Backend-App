# Playerlytics Backend App

Welcome to the **Playerlytics Backend App**, a Django-based backend supporting the Playerlytics platform. This backend powers AI-driven predictions, fraud detection, chatbot interactions, and player analysis, while managing both structured and unstructured data.

---

## Table of Contents

- [About](#about)
- [Features](#features)
- [Architecture](#architecture)
- [Databases](#databases)
- [Technologies](#technologies)
- [Getting Started](#getting-started)

---

## About

The Playerlytics Backend App provides a robust and scalable server-side solution for the Playerlytics platform. It integrates AI models, real-time data processing, and database management to deliver accurate insights about African football players.  
This backend project was developed following the **CRISP-DM (Cross-Industry Standard Process for Data Mining) methodology**, ensuring a structured approach to data understanding, preparation, modeling, evaluation, and deployment for AI-driven insights.



Key responsibilities include:

- Player market value prediction.
- Fraud detection in transfers.
- Real-time player analysis.
- Body measurement and age detection using AI.
- Chatbot service for user queries.

---

## Features

1. **Player Value Prediction**  
   Implements an AI model that analyzes over 100 parameters to accurately estimate the market value of football players.

2. **Chatbot Integration**  
   Provides a virtual assistant capable of answering queries about players and club statistics in Africa.

3. **Body Measurement Detection**  
   Uses AI to analyze player body metrics to improve accuracy in predictions and performance analysis.

4. **Age Detection**  
   Utilizes the **DeepFace** library to assist in verifying the age of players for accuracy in the model and fraud detection.

5. **Comprehensive Backend Classes**  
   Contains all necessary models and classes for handling users, admins, sub-admins, clubs, players, and AI outputs.

---

## Architecture

The backend is organized using Django’s **Model-View-Template (MVT)** architecture:

- **Models:** Define database structures for players, clubs, admins, and AI analysis results.  
- **Views:** Handle API endpoints and business logic for predictions, fraud detection, and chatbot responses.  
- **Serializers:** Facilitate JSON serialization and API responses.  
- **AI Integration:** Connects models for prediction, age detection, and body measurement directly with frontend requests.

---

## Databases

The backend supports **both structured and unstructured data**:

1. **Structured Data (SQL)**  
   - Initially implemented with **PostgreSQL**.  
   - Later migrated to **NEON PostgreSQL** for a cloud-based, scalable SQL database solution.  

2. **Unstructured Data (NoSQL)**  
   - Initially implemented with **MongoDB**.  
   - Later migrated to **MongoDB Atlas** for cloud hosting and easier management of unstructured player data, logs, and AI outputs.

---

## Technologies

- **Backend Framework:** Django (Python)  
- **AI Libraries:** DeepFace, Tenseflow, Pytorch, Pytorch Vision and other libraries for data manipulation 
- **Databases:** PostgreSQL / NEON PostgreSQL, MongoDB / MongoDB Atlas  
- **API Handling:** Django REST Framework (DRF)  
- **Authentication:** Django built-in authentication and role-based access  
- **Data Processing:** Handles structured player metrics, unstructured logs, and AI-generated predictions

---

## Getting Started

1. Clone the repository:  
   ```bash
   git clone https://github.com/malek-messaoudii/Playerlytics-Backend-App.git

2. Navigate to the project directory:  
   ```bash
   cd Playerlytics-Backend-App

3. Create and activate a virtual environment:  
   ```bash
   python -m venv venv
   venv\Scripts\activate 

4. Install dependencies:  
   ```bash
   pip install -r requirements.txt

5. Apply database migrations:  
   ```bash
   python manage.py makemigrations
   python manage.py migrate

7. Access the backend at http://127.0.0.1:8000 for API endpoints.  
