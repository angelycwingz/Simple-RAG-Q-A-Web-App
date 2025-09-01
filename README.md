# Rag App

## Project Description
Rag App is a Simple RAG Q&A Web App project that demonstrates the integration of a FastAPI backend with a Python-based frontend. The application is designed to showcase the capabilities of FastAPI for building robust APIs and Python for creating interactive user interfaces. This project combines FastAPI (file upload, document storage, simple retrieval) with Streamlit (UI for upload, querying, and results display). In conclusion, this project takes one or more user uploaded files(.txt or .md only), then takes a user question, runs retrieval on uploaded docs, returns top relevant chunk(s).



## Project Structure
The project is organized into the following directories:

- **backend/**: Contains the FastAPI backend implementation.
  - `main.py`: The entry point for the FastAPI application.
  - `retriever.py`: Contains logic for data retrieval.
  - `schemas.py`: Defines the data models and schemas used in the application.
  - `__pycache__/`: Stores compiled Python files.

- **frontend/**: Contains the Python-based frontend application.
  - `app.py`: The entry point for the frontend application.

- **docs/**: Docs directory is created automatically when user uploads a file. Thus, it contains user uploaded files.

## Requirements
To run this project, ensure you have the following installed:

- Python 3.10 or higher
- FastAPI
- Uvicorn (for running the FastAPI server)

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd Rag App
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
### Running the Backend
1. Navigate to the `backend/` directory:
   ```bash
   cd backend
   ```
2. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```
3. The backend will be available at `http://127.0.0.1:8000`.

### Running the Frontend
1. Navigate to the `frontend/` directory:
   ```bash
   cd frontend
   ```
2. Start the frontend application:
   ```bash
   python app.py
   ```

## Features
- FastAPI backend for handling API requests.
- Python-based frontend for user interaction.
- Modular project structure for easy scalability.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Author
Aditya Tandon
