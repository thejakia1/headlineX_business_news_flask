# HeadlineX — Latest Business News

A simple Flask app that fetches the latest business headlines from the NewsAPI and displays them in a clean and responsive UI.

## Features
- Fetches real-time business news
- Uses NewsAPI's public endpoint
- Minimal UI with title, description, image, author, published date, and a “Read more” link
- Built with Flask, HTML and CSS

## Tech Stack
- Python
- Flask
- NewsAPI
- HTML / CSS


## Setup

### 1. Clone the repository
```bash
git clone git@github.com:thejakia1/headlineX_business_news_flask.git
cd headlineX_business_news_flask
```

### 2. Create and activate a virtual environment (optional)
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your API key (Get your API key from newsapi.org)
```bash
NEWS_API_KEY=your_api_key_here
```

### 5. Run the app
```bash
python app.py
```
