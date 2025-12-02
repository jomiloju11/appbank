# AppBank – Personal Finance & Budget Tracker

AppBank is a clean, Apple-inspired web app for tracking your expenses, managing budgets, and visualizing your spending trends — all with an elegant, modern interface.

## Features

- 🧾 **Add & View Expenses**: Quickly log expenses with category, amount, date, and notes.
- 🏦 **Budget Planning**: Set a budget period, visualize progress, and monitor remaining funds.
- 📈 **Analytics Dashboard**: Interactive charts and summaries with a beautiful, minimal Apple aesthetic.
- 🗑️ **Delete Budgets**: Remove your current budget with a single click.
- ✨ **Responsive Design**: Looks great on desktop and mobile.
- 🔒 **Authentication**: User registration and login.

## Screenshots

<!-- Optionally add screenshots here -->

## Getting Started



### 1. Run the app

```bash
flask run
```

Visit [http://127.0.0.1:5000/](http://127.0.0.1:5000/) in your browser.

---

## Project Structure

```
appbank/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── forms.py
│   ├── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── budget.html
│   │   └── ...
│   └── static/
│       ├── css/
│       └── js/
├── requirements.txt
├── run.py
└── README.md
```

---

## Customization

- **Change currency**: Edit the currency symbol in templates (`dashboard.html`, `budget.html`).
- **Analytics colors**: Adjust Chart.js colors in `dashboard.html` `<script>` section.
- **Theme**: Uses SF Pro Display and neutral colors for an Apple Pay-inspired look.

---

## License

MIT License

---

## Credits

Created by [Your Name]  
Inspired by Apple’s visual language.