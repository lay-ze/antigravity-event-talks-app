# BigQuery Release Radar 📡

A beautiful, real-time dashboard tracker for Google Cloud BigQuery release notes. This application pulls Google Cloud's official Atom feeds, parses daily multi-item releases, filters updates by category (Features, Changes, Deprecations), and helps you instantly share updates on social media.

## Features

- **Real-Time RSS Feed Fetching**: Pulls updates live from the official Google Cloud BigQuery RSS/Atom feed.
- **Granular Parsing**: Automatically splits daily composite logs into individual, categorized sub-updates.
- **Dynamic Category Filters**: Filter logs by `Feature`, `Change`, or `Deprecation` badges.
- **Instant Search**: Search through update bodies, dates, and category types in real-time.
- **Twitter/X Composer Integration**: Selecting an update automatically drafts a tweet conforming to Twitter's length limits and embeds the resource link.
- **Sleek UI/UX**: Designed with a premium dark mode, glassmorphism components, and subtle interactive animations.

## Architecture

```
bq-release-notes/
├── app.py           # Flask backend (RSS fetcher, text sanitization, and JSON API)
├── templates/
│   └── index.html   # Vanilla CSS/JS single-page application dashboard
└── README.md        # Documentation
```

### Backend (`app.py`)
- Written in **Python** + **Flask**.
- Fetches the XML feed dynamically using `urllib.request`.
- Uses regex-based segment division to isolate multiple updates within a single day's feed block.
- Sanitizes raw HTML contents for clean plain-text sharing.

### Frontend (`templates/index.html`)
- Built using **Vanilla JavaScript** & **CSS custom properties**.
- Uses [Google Fonts](https://fonts.google.com/) (Outfit & Plus Jakarta Sans) and [FontAwesome](https://fontawesome.com/) icons.
- Performs instant client-side filtering and character limit calculation (handling X's 23-character URL limit).

## Getting Started

### Prerequisites

- Python 3.x
- Flask (`pip install Flask`)

### Installation & Run

1. Clone the repository or navigate to the project directory:
   ```bash
   cd bq-release-notes
   ```

2. Run the application:
   ```bash
   python app.py
   ```

3. Open your browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```

## License

This project is open-source and available under the MIT License.
