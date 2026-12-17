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

**Prerequisites:** Python 3.9 or newer.

```bash
# 1. Clone the repository
git clone https://github.com/GraceChege831/personal-finance-dashboard.git
cd personal-finance-dashboard

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py
```

Then open <http://127.0.0.1:5000> in your browser.

## Project Structure

```text
personal-finance-dashboard/
├── app.py              # Flask application and routes
├── templates/          # HTML templates
├── static/             # CSS stylesheets and assets
├── data/               # CSV files for income, budgets and savings
├── requirements.txt    # Python dependencies
└── README.md
```

## Roadmap

- Charts for spending and savings trends (Matplotlib or Chart.js)
- Monthly summary and CSV export
- Input validation and unit tests
- Deploy to Render

## Author

**Grace Chege**: [GitHub](https://github.com/GraceChege831) · [LinkedIn](https://linkedin.com/in/grace-chege)
