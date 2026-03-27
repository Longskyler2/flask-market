# Flask Market

A simple online marketplace web app built with Flask. Users can register an account, browse items, purchase them using their account balance, and sell them back to the market.

## Features

- User registration and login with secure password hashing
- Each account starts with a $5,000 balance
- Browse all available market items
- **More Info** modal with item photo and description
- **Purchase** items — deducted from your balance (blocked if insufficient funds)
- **Sell** items you own back to the market for a full refund
- Flash notifications for all key actions
- Responsive dark-themed UI built with Bootstrap 4

## Tech Stack

- **Python** 3.9.6
- **Flask** — web framework
- **Flask-SQLAlchemy** — database ORM (SQLite)
- **Flask-Login** — user session management
- **Flask-WTF** — form handling and CSRF protection
- **Flask-Bcrypt** — password hashing
- **Bootstrap 4** — frontend styling

## Project Structure

```
FlaskMarket/
├── run.py                  # Entry point — creates DB, seeds items, starts server
├── requirements.txt
├── market/
│   ├── __init__.py         # App factory and extensions
│   ├── models.py           # User and Item database models
│   ├── forms.py            # WTForms form classes
│   ├── routes.py           # All route handlers
│   ├── static/
│   │   └── item_images/    # Item photos
│   └── templates/
│       ├── base.html
│       ├── home.html
│       ├── market.html
│       ├── register.html
│       └── login.html
```

## Setup

**1. Clone the repository**
```bash
git clone https://github.com/your-username/FlaskMarket.git
cd FlaskMarket
```

**2. Create and activate a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the app**
```bash
python run.py
```

The database is created and seeded with items automatically on first run.

**5. Open in your browser**
```
http://127.0.0.1:5000
```

> **macOS note:** Port 5000 may be blocked by AirPlay Receiver. To disable it, go to **System Settings → General → AirDrop & Handoff** and turn off AirPlay Receiver. Alternatively, change the port in `run.py` to `app.run(debug=True, port=5001)`.

## Usage

1. Click **Register** to create an account
2. Browse available items on the **Market** page
3. Click **More Info** to see item details and photo
4. Click **Purchase this Item** to buy — your balance updates instantly
5. Owned items appear in the **Your Items** section, where you can sell them back
