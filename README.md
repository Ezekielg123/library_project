# Library Data Pipeline Project

## Overview
This project demonstrates a simple **data pipeline** for managing library book records.
It reads book data from a CSV file and stores it in an SQLite database.

## Project Type
Data Engineering / Python Backend (Beginner)

## Description
- Reads book data from a CSV file
- Inserts and manages records in an SQLite database
- Demonstrates basic ETL (Extract, Transform, Load) concepts
- Useful for learning databases with Python

## Technologies Used
- Python
- SQLite
- CSV
- Pandas (if extended)

## Project Structure
library_project/ │── library_pipeline.py │── library.db │── new_books.csv │── README.md │── .gitignore
Copy code

## How to Run

### 1. Run the pipeline
```bash
python library_pipeline.py


##Output
Creates/updates library.db
Inserts book records from new_books.csv


##Author
Ezekiel