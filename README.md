
DLTC Booking Checker - Internal Deployment Package
=================================================

This package contains:
- frontend/        - static single-file frontend (index.html)
- backend/         - Flask backend that serves cached slot data and an update endpoint
- scraper/         - Selenium-based scraper template that posts data to the backend

Security note: Do NOT expose your API key publicly. Keep this system internal while testing.

Quick start (local)
-------------------
1. Backend (local)
   - Create virtualenv, install requirements:
     python -m venv venv
     source venv/bin/activate
     pip install -r backend/requirements.txt
   - Start backend (set API key and optional data file):
     export DLTC_API_KEY=supersecret
     export DLTC_DATA_FILE=backend/data/slots.json
     python backend/app.py
   - Backend will be at http://localhost:5000

2. Scraper (local)
   - Install Chrome & matching chromedriver in PATH
   - Install selenium: pip install selenium requests
   - Set environment variables:
     export DLTC_BACKEND_API=http://localhost:5000
     export DLTC_API_KEY=supersecret
   - Run scraper:
     python scraper/dltc_scraper.py

3. Frontend (local)
   - Edit frontend/index.html and replace {{API_URL}} with http://localhost:5000
   - Open frontend/index.html in your browser

Deploying backend to Railway
----------------------------
1. Push backend folder to GitHub repo
2. Create a new Railway project, link GitHub repo and deploy the backend folder
3. Set environment variable DLTC_API_KEY in Railway secrets (same key scraper will use)
4. Set DLTC_DATA_FILE to backend/data/slots.json or use a mounted storage if supported

Running scraper (recommended approach)
-------------------------------------
- Do NOT run the scraper directly on Railway/Vercel (headless browser requirements).
- Run scraper on a local server, VPS, or small cloud VM with Chrome & chromedriver installed.
- Schedule it via cron or systemd timer to run every 10-30 minutes and push updates to the backend.
- Example cron entry (every 15 minutes):
  */15 * * * * cd /path/to/package && /path/to/venv/bin/python scraper/dltc_scraper.py >> /var/log/dltc_scraper.log 2>&1

Notes & Next steps
------------------
- Update the scraper with real selectors after inspecting the NaTIS booking pages.
- Add caching, rate-limiting and exponential backoff to avoid IP bans.
- Consider using residential proxies and CAPTCHA handling if necessary (risky).
- For production or public use, request official API access from RTMC/NaTIS.
