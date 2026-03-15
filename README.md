# AI Business Assistant

AI-powered backend that analyzes sales data and generates business insights.

## Features

- Upload CSV sales data
- Automatic sales analytics
- AI-powered business recommendations
- Business question answering API

## Tech Stack

- Python
- FastAPI
- Pandas
- REST API

## API Endpoints

POST /upload-sales  
Upload CSV file and receive AI insights.

GET /ask-business-ai  
Ask business questions.

## Example CSV

date,product,quantity,price  
2026-03-10,rice,2,50  
2026-03-10,wheat,1,40  

## Run Locally

```bash
pip install -r requirements.txt
cd app
uvicorn main:app --reload