# Digital Health Intelligence Platform (Windows, No Docker)

## What you have
- A minimal FastAPI backend (backend/)
- A Streamlit dashboard (frontend/)
- A sample data insertion script (sample_data/)
- A placeholder model wrapper (backend/model.py) — replace with your TensorFlow model if available.

## How to run (Windows)
1. Install Python (3.9+ recommended) and pip.
2. Install MongoDB Community Server and start the MongoDB service.
   - e.g., open PowerShell as admin: net start MongoDB
3. Insert sample data:
   powershell
   python sample_data\insert_sample_data.py
   
4. Backend:
   powershell
   cd backend
   python -m venv venv
   .\\venv\\Scripts\\Activate.ps1
   pip install -r requirements.txt
   uvicorn main:app --reload
   
5. Frontend:
   powershell
   cd frontend
   python -m venv venv
   .\\venv\\Scripts\\Activate.ps1
   pip install -r requirements.txt
   streamlit run app.py
   
6. Open Streamlit at http://localhost:8501 and FastAPI at http://127.0.0.1:8000/docs.

## Notes
- The backend/model.py currently uses a simple heuristic to return a "prediction". Replace with your TensorFlow model & preprocessing when ready.
- If you plan to use a real TensorFlow model, add tensorflow to backend/requirements.txt and set MODEL_PATH environment variable or modify model.py accordingly.