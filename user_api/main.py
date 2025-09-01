from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
import pyodbc

# --- Database Configuration ---
# Replace with your actual connection string
DATABASE_CONNECTION_STRING = "DRIVER={ODBC Driver 17 for SQL Server};SERVER=PRITI_LAPTOP;DATABASE=DevDb;UID=user1;PWD=password"  # IMPORTANT: Replace with your credentials
# Example for Windows Authentication
# DATABASE_CONNECTION_STRING = "DRIVER={ODBC Driver 17 for SQL Server};SERVER=your_server;DATABASE=DevDb;Trusted_Connection=yes;"


# --- Pydantic Models ---
class User(BaseModel):
    Id: int = None  # Auto-incrementing
    Username: str
    TenantId: int

# --- FastAPI App ---
app = FastAPI()

# --- Dependency Injection (Database Connection) ---
def get_db():
    try:
        conn = pyodbc.connect(DATABASE_CONNECTION_STRING)
        yield conn
    finally:
        conn.close()

# --- API Endpoints ---

# 2. Read (GET) - Get All Users
@app.get("/users/", response_model=list[User])
def get_all_users(db: pyodbc.Connection = Depends(get_db)):
    """Retrieves all users from the database."""
    try:
        cursor = db.cursor()
        cursor.execute("SELECT Id, Username, TenantId FROM Users")
        rows = cursor.fetchall()
        users = [User(Id=row[0], Username=row[1], TenantId=row[2]) for row in rows]
        return users
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


# --- Running the App ---
# 1.  Save this code as `main.py`.
# 2.  Install FastAPI and Uvicorn: `pip install fastapi uvicorn pyodbc`
# 3.  Run the app: `uvicorn main:app --reload`
# 4.  Open your browser and go to: `http://127.0.0.1:8000/docs` to see the API documentation.
