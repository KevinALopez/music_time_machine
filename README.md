Billboard Playlist Time Machine
===============================

This script asks for a target date, scrapes the Billboard Hot 100 chart for that day, and builds a matching playlist in YouTube Music using the YT Music API. It is handy for revisiting the hits from any moment in time or for building a nostalgia playlist in seconds.

Features
--------
- Fetches Billboard Hot 100 songs for any date supported by the archive.
- Creates a titled YouTube Music playlist populated with matching tracks.
- Reports progress for each song so you can see what could not be matched.

Requirements
------------
- Python 3.9 or newer.
- A YouTube Music account and valid headers exported to `browser.json`.
- Python packages: `requests`, `beautifulsoup4`, `ytmusicapi`.

Getting Started
---------------
1. **Clone the repository**

   ```bash
   git clone <repo-url>
   cd <repo-folder>
   ```

2. **Install dependencies** (optional but recommended inside a virtual environment):

   ```bash
   pip install -r requirements.txt  # if you maintain one
   pip install requests beautifulsoup4 ytmusicapi
   ```

3. **Authenticate with YouTube Music**:
   - Visit <https://ytmusicapi.readthedocs.io/en/latest/setup/browser.html> for the full guide.
   - Use your browser’s developer tools while logged into YouTube Music to copy the request headers from any authenticated request (usually a call to `music.youtube.com`).
   - Paste those header key/value pairs into `browser.json`. Only the fields used by `ytmusicapi` need values, but keeping the full set from the example is fine.

Usage
-----
```bash
python main.py
```

1. Enter a date in `YYYY-MM-DD` format when prompted (e.g., `1995-08-12`).
2. The script downloads the corresponding Billboard Hot 100 chart.
3. It creates a YouTube Music playlist named `Top 100 Billboard Hits <date>` and attempts to add each song.
4. Progress messages note successes and any songs that could not be found.

Tips & Troubleshooting
----------------------
- If you see an HTTP error, double-check the date format and ensure Billboard has data for that day.
- Missing songs are often due to regional restrictions or alternate track titles; try editing them manually after the playlist is created.
- If authentication fails, refresh the headers in `browser.json`—they can expire.

Contributing
------------
Feel free to open issues or pull requests with refinements, bug fixes, or new features.

