# Personal Finance Web Dashboard

A lightweight web app built with **Python (Flask)** for tracking income sources, managing monthly budgets and following savings goals. Data is kept in plain CSV files, so there is no database to set up.

## Features

- **Income tracking:** log and review multiple income sources in one place.
- **Monthly budgeting:** set monthly budget allocations and compare them against spending.
- **Savings goals:** track progress toward personal savings targets over time.
- **Simple storage:** records live in local CSV files, so you can open or back them up in any spreadsheet tool.

## Tech Stack

| Layer           | Tools         |
| --------------- | ------------- |
| Backend         | Python, Flask |
| Frontend        | HTML5, CSS3   |
| Storage         | CSV files     |
| Version control | Git, GitHub   |

## Getting Started

````bash
# 1. Clone the repository
git clone https://github.com/GraceChege831/Financial-Dashboard.git
cd Financial-Dashboard

# 2. (Optional) Create and activate a virtual environment
python -m venv venv
source venv/Scripts/activate     # Mac/Linux: source venv/bin/activate

# 3. Install dependencies
pip install flask

# 4. Run the app
python Financial_Dashboard.py


 Then open http://127.0.0.1:5000 in your browser.

## Project Structure

```text
Financial-Dashboard/
├── Financial_Dashboard.py  # Main Flask application and routes
├── templates/
│   └── index.html          # HTML template
├── static/
│   └── style.css           # CSS stylesheet
├── transactions.csv        # CSV storage for income, budgets & savings
├── app.py                  # Placeholder / alternate entry point (optional)
└── README.md
````

## Roadmap

- Charts for spending and savings trends (Matplotlib or Chart.js)
- Monthly summary and CSV export
- Input validation and unit tests
- Deploy to Render

## Author

**Grace Chege**: [GitHub](https://github.com/GraceChege831) · [LinkedIn](https://linkedin.com/in/grace-chege-338966340)

```

```
