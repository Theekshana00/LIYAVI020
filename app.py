from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import csv
import os

app = FastAPI()

# Web eke idala data enna awasara dima (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserPurchase(BaseModel):
    name: str
    phone: str
    address: str
    deliveryMethod: str

@app.post("/save-data")
async def save_data(data: UserPurchase):
    file_path = 'poth_orders.csv'
    # File eka nathnam Header eka liyanawa
    file_exists = os.path.isfile(file_path)
    
    with open(file_path, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['Name', 'Phone', 'Address', 'Method'])
        writer.writerow([data.name, data.phone, data.address, data.deliveryMethod])
    
    return {"message": "Details saved successfully!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)