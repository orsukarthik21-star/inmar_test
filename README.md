# Inmar Assignment - Karthik Orsu

Flask + SQLite APIs for Q1, Q2, Q3

## How to Run
pip install -r requirements.txt

python app.py

Open: http://127.0.0.1:5000/api/v1/location

## APIs

### Q1 - Location Hierarchy
- GET /api/v1/location
- GET /api/v1/location/1/department
- GET /api/v1/location/1/department/1/category
- GET /api/v1/location/1/department/1/category/1/subcategory
- GET /api/v1/location/1/department/1/category/1/subcategory/1

### Q2 - SKUs
- GET /api/v1/skus

### Q3 - SKU Search
- POST /api/v1/sku/search
- Body: ["Perimeter","Bakery","Bakery Bread","Bagels"]
- Result: SKU 1 & 14
