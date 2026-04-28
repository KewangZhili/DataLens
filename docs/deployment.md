# Deployment

## Local

```bash
./setup.sh        # First time — installs Java, builds, launches
./start.sh        # After that — just launches
```

## Docker

```bash
docker build -t datalens .
docker run -p 8085:8085 datalens
```

Open `http://localhost:8085`.

---

## Free Cloud Hosting

### Render.com

1. Push this repo to GitHub
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Render detects `render.yaml` and configures everything
5. Deploy — live at `https://datalens-xxxx.onrender.com`

> Free tier spins down after inactivity. First request after sleep takes ~30s.

### Railway.app

1. Push to GitHub
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. Select your repo — Railway detects the Dockerfile
4. Add environment variable: `PORT=8085`
5. Deploy — live URL generated automatically

### Fly.io

```bash
curl -L https://fly.io/install.sh | sh   # install flyctl
cd DataLens
fly launch      # follow the prompts
fly deploy
```

---

## Notes

- All three platforms have free tiers sufficient for demo use
- The app connects to databases over the network — cloud-hosted DataLens can only reach databases with public endpoints (or databases on the same platform)
- For connecting to local databases from a cloud deployment, consider tunneling tools like ngrok
- SQLite and H2 work out of the box since they're embedded in the JAR process
