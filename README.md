# AI-Assisted Box Selection System

A small Django application that recommends the lowest-cost shipping box which passes a simple dimensional, volume, and weight feasibility check.

## Requirements
- Python 3.10+
- Django 5.x

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python manage.py makemigrations boxes
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` (it redirects to the admin) and add Products, ShippingBoxes, Orders, and OrderItems. Then visit `/orders/<order_id>/recommendation/`.

## Run tests
```bash
python manage.py test
```

## Recommendation approach and assumptions
1. Calculate the order's total weight and total product volume, including quantities.
2. Reject boxes whose maximum weight or internal volume is insufficient.
3. Check that each product individually fits inside the box in at least one axis orientation.
4. From the remaining boxes, choose the lowest-cost box.

**Important limitation:** this is a heuristic, not a complete 3-D bin-packing algorithm. Passing the individual-dimension and total-volume checks does not prove that multiple differently shaped products can physically be arranged together. A production system would need a proper packing algorithm and safety allowance for packaging material.

## Design choices
- `Product` and `ShippingBox` store physical dimensions and weights/costs.
- `Order` and `OrderItem` represent an order containing product quantities.
- Recommendation logic is isolated in `boxes/services.py` for easier testing.
- Django admin provides a basic way to manage data.

## Before submission
- Review the code and make sure you can explain each model and algorithm.
- Run the tests yourself and paste the real terminal output into `TEST_OUTPUT.md`.
- Fill in `AI_USAGE.md` truthfully.
- Export your actual chat transcript yourself. The assignment explicitly says not to use AI to generate that transcript.
- Write the “What I learned” response yourself, in your own words.
- Push the project to your own GitHub repository.
