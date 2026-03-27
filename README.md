# GradMatch - Global Graduate School Lab Finder

**GradMatch** is an open-source graduate school lab finder that helps students discover research labs worldwide. Currently covering Japan (Tokyo Tech, Osaka University), with Korea (SNU, KAIST), USA, UK, Germany, and Australia coming soon.

## Supported Universities

### 🇯🇵 Japan
- **Tokyo Institute of Technology (Tokyo Tech)** - Science, Engineering, Computer Science, and more
- **Osaka University (大阪大学)** - All faculties including Engineering, Science, Medicine, Pharmacy, and more

### 🇰🇷 Korea (Coming Soon)
- Seoul National University (SNU)
- KAIST

### 🌍 More Coming
- USA, UK, Germany, Australia

## Features

- 🔍 **Lab Search** - Filter by research area, department, language of instruction
- 🎓 **University Coverage** - Multiple universities across multiple countries
- 💰 **Scholarships** - MEXT, university scholarships, and more
- 📊 **Smart Matching** - AI-powered lab matching based on your interests
- 📁 **Application Tracker** - Track your applications from planning to result
- 👤 **User Dashboard** - Save labs, track deadlines, manage applications

## Local Development

```bash
# Clone and enter directory
cd gradschool-finder-v2

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Open [http://localhost:5001](http://localhost:5001) in your browser.

## Deployment

### Railway (Recommended)

1. Push your code to GitHub
2. Connect the repo to [Railway](https://railway.app)
3. Add environment variables in Railway dashboard:
   - `SECRET_KEY` — a secure random string (e.g., `openssl rand -hex 32`)
   - `FLASK_ENV=production`
   - `DATABASE_PATH=gradschool.db`
4. Set the start command: `python app.py`
5. Railway auto-detects Python and installs `requirements.txt`

Railway provides a persistent PostgreSQL/SQLite disk — no extra setup needed.

### Render

1. Push to GitHub
2. Create a new **Web Service** on [Render](https://render.com)
3. Connect your repo
4. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`
5. Add environment variables:
   - `SECRET_KEY` — a secure random string
   - `FLASK_ENV=production`
   - `DATABASE_PATH=gradschool.db`
6. Deploy

### Fly.io

1. Install `flyctl`: https://fly.io/docs/flyctl/install/
2. From project directory:
   ```bash
   fly launch
   fly secrets set SECRET_KEY="$(openssl rand -hex 32)"
   fly deploy
   ```
3. The `Dockerfile` (below) handles the build.

## Docker Deployment

```bash
# Build image
docker build -t gradmatch .

# Run with Docker Compose (recommended)
docker-compose up -d

# Or run manually
docker run -d -p 5001:5001 \
  -e SECRET_KEY='your-secret-key' \
  -e FLASK_ENV=production \
  -v gradmatch_data:/data \
  gradmatch
```

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `SECRET_KEY` | Yes (prod) | Auto-generated | Flask secret key for sessions. **Must set in production.** |
| `FLASK_ENV` | No | — | Set to `development` to enable debug mode. `production` disables it. |
| `DATABASE_PATH` | No | `gradschool.db` | Path to SQLite database file |
| `PORT` | No | `5001` | Port to listen on (used by Railway/Render/Fly.io) |

Generate a secure secret key:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## Database

The app uses SQLite (`gradschool.db`). Data persists in the `./uploads` directory for file attachments and `./gradschool.db` for the database.

On first run, the database is auto-initialized and populated with sample scholarship data via `init_db()` and `add_sample_scholarships()`.

## Populating Lab Data

Run the population script to populate all universities and faculties:

```bash
python populate_all_faculties.py
```

This will populate data for:
- Tokyo Institute of Technology (Tokyo Tech)
- Osaka University

## Tech Stack

- **Backend:** Flask 3.0, Python 3
- **Database:** SQLite
- **Frontend:** HTML/CSS/JS (no framework)
- **Deployment:** Docker, Railway, Render, Fly.io

## Contributing

This is an open-source project aimed at helping students find their perfect research lab globally. Contributions welcome!
