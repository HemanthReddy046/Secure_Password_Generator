# 🚀 Deployment Guide

This Secure Password Generator can be deployed on various cloud platforms. Choose the one that best fits your needs.

## 🌐 Supported Platforms

### 1. Render (Recommended)
**Free tier available, easy setup**

1. Fork this repository
2. Connect to [Render](https://render.com)
3. Create a new Web Service
4. Connect your GitHub repository
5. Render will automatically detect the `render.yaml` configuration
6. Deploy! 🎉

**Manual Setup:**
- Runtime: Python 3
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`

### 2. Heroku
**Simple deployment with Git**

1. Install [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
2. Clone and navigate to the project
```bash
git clone <your-repo>
cd secure-password-generator
```
3. Create and deploy:
```bash
heroku create your-app-name
git push heroku main
```

The `Procfile` and `runtime.txt` files are already configured.

### 3. Vercel
**Great for serverless deployment**

1. Install Vercel CLI: `npm i -g vercel`
2. Navigate to project directory
3. Run: `vercel`
4. Follow the prompts

Or deploy directly from GitHub at [vercel.com](https://vercel.com)

### 4. Railway
**Simple deployment**

1. Connect to [Railway](https://railway.app)
2. Connect your GitHub repository
3. Railway auto-detects Python and deploys
4. Set environment variable: `PORT=8000`

### 5. Google Cloud Run
**Containerized deployment**

1. Build the Docker image:
```bash
docker build -t password-generator .
```
2. Tag for Google Container Registry:
```bash
docker tag password-generator gcr.io/YOUR-PROJECT-ID/password-generator
```
3. Push to registry:
```bash
docker push gcr.io/YOUR-PROJECT-ID/password-generator
```
4. Deploy to Cloud Run:
```bash
gcloud run deploy --image gcr.io/YOUR-PROJECT-ID/password-generator --platform managed
```

### 6. AWS (Various Options)

#### AWS App Runner
1. Create an `apprunner.yaml`:
```yaml
version: 1.0
runtime: python3
build:
  commands:
    build:
      - pip install -r requirements.txt
run:
  runtime-version: 3.11
  command: gunicorn app:app --bind=0.0.0.0:8000
  network:
    port: 8000
  env:
    - name: PORT
      value: "8000"
```

#### AWS Elastic Beanstalk
1. Install EB CLI
2. Initialize: `eb init`
3. Deploy: `eb deploy`

#### AWS Lambda (Serverless)
Use the Vercel deployment method or adapt for AWS Lambda with Zappa.

### 7. DigitalOcean App Platform
1. Connect to [DigitalOcean Apps](https://cloud.digitalocean.com/apps)
2. Connect your repository
3. Configure:
   - Runtime: Python
   - Build Command: `pip install -r requirements.txt`
   - Run Command: `gunicorn app:app`

### 8. Azure Web Apps
1. Create a Web App in Azure Portal
2. Configure deployment from GitHub
3. Set Python runtime version to 3.11

### 9. Docker Deployment

#### Local Docker
```bash
docker build -t password-generator .
docker run -p 5000:5000 password-generator
```

#### Docker Compose
```yaml
version: '3.8'
services:
  password-generator:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
```

## 🔧 Environment Variables

Most platforms automatically handle the `PORT` variable. For custom setups:

| Variable | Default | Description |
|----------|---------|-------------|
| `PORT` | 5000 | Port the application runs on |
| `FLASK_ENV` | production | Flask environment |

## 🏃‍♂️ Local Development

Run locally for testing:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

Visit: http://localhost:5000

## 📊 Platform Comparison

| Platform | Free Tier | Ease of Use | Performance | Custom Domain |
|----------|-----------|-------------|-------------|---------------|
| Render | ✅ Yes | 🟢 Easy | 🟢 Good | ✅ Yes |
| Heroku | ❌ No* | 🟢 Easy | 🟢 Good | ✅ Yes |
| Vercel | ✅ Yes | 🟢 Easy | 🟡 Serverless | ✅ Yes |
| Railway | ✅ Yes | 🟢 Easy | 🟢 Good | ✅ Yes |
| Google Cloud | 🟡 Credits | 🟡 Medium | 🟢 Excellent | ✅ Yes |
| AWS | 🟡 Credits | 🟡 Medium | 🟢 Excellent | ✅ Yes |

*Heroku removed free tier in November 2022

## 🔒 Security Considerations

- All password generation happens server-side using cryptographically secure methods
- No passwords are logged or stored
- HTTPS is enforced on all production deployments
- Consider adding rate limiting for production use

## 🆘 Troubleshooting

### Common Issues:

1. **Build fails**: Check Python version compatibility
2. **App crashes**: Verify all dependencies in `requirements.txt`
3. **Port issues**: Ensure the app binds to `0.0.0.0:$PORT`

### Debug locally:
```bash
export FLASK_DEBUG=1
python app.py
```

## 📝 Next Steps

After deployment:
1. Test the application thoroughly
2. Set up monitoring (most platforms provide this)
3. Configure custom domain (optional)
4. Set up CI/CD for automatic deployments

Happy deploying! 🚀