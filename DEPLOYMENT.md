# Deployment Guide - Manila Heat Index Analyzer

## Local Development Deployment

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Quick Start

1. Run the setup script:

   - Windows: `setup.bat`
   - Linux/Mac: `bash setup.sh`

2. Start backend (Terminal 1):

   ```bash
   cd backend
   source venv/bin/activate  # Windows: venv\Scripts\activate
   python app.py
   ```

3. Start frontend (Terminal 2):

   ```bash
   cd frontend
   npm start
   ```

4. Open http://localhost:3000

## Production Deployment

### Docker Deployment (Recommended)

1. **Create Dockerfile for Backend**:

   ```dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   EXPOSE 5000
   CMD ["python", "app.py"]
   ```

2. **Create Dockerfile for Frontend**:

   ```dockerfile
   FROM node:16-alpine
   WORKDIR /app
   COPY package*.json ./
   RUN npm install
   COPY . .
   RUN npm run build
   EXPOSE 3000
   CMD ["npm", "start"]
   ```

3. **Docker Compose**:
   ```yaml
   version: "3.8"
   services:
     backend:
       build: ./backend
       ports:
         - "5000:5000"
       environment:
         - FLASK_ENV=production

     frontend:
       build: ./frontend
       ports:
         - "3000:3000"
       depends_on:
         - backend
   ```

### Cloud Deployment Options

#### 1. Heroku

- Backend: Deploy Flask app to Heroku
- Frontend: Deploy React app to Heroku or Netlify
- Add Procfile: `web: python app.py`

#### 2. AWS

- Backend: Deploy to Elastic Beanstalk or Lambda
- Frontend: Deploy to S3 + CloudFront
- Database: RDS if needed

#### 3. Digital Ocean

- Use App Platform for both frontend and backend
- Or deploy to Droplets with reverse proxy

#### 4. Vercel/Netlify

- Frontend: Deploy React app
- Backend: Deploy as serverless functions

### Environment Variables

#### Backend (.env file)

```bash
FLASK_ENV=production
NASA_API_KEY=your_api_key_here
ALLOWED_ORIGINS=https://yourdomain.com
DEBUG=False
```

#### Frontend (.env file)

```bash
REACT_APP_API_URL=https://your-api-domain.com
REACT_APP_ENVIRONMENT=production
```

### Production Optimizations

#### Backend

1. Use Gunicorn as WSGI server:

   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

2. Add production requirements:

   ```txt
   gunicorn==20.1.0
   python-dotenv==1.0.0
   ```

3. Configure CORS properly:
   ```python
   CORS(app, origins=['https://yourdomain.com'])
   ```

#### Frontend

1. Build for production:

   ```bash
   npm run build
   ```

2. Serve with nginx or static hosting

3. Configure API proxy in package.json:
   ```json
   "homepage": "https://yourdomain.com",
   "proxy": "https://your-api-domain.com"
   ```

### Security Considerations

1. **API Security**:

   - Add rate limiting
   - Validate all inputs
   - Use HTTPS only
   - Set proper CORS origins

2. **Frontend Security**:

   - Use environment variables for API URLs
   - Implement content security policy
   - Sanitize user inputs

3. **Infrastructure**:
   - Use HTTPS certificates
   - Regular security updates
   - Monitor for vulnerabilities

### Monitoring & Logging

1. **Backend Logging**:

   ```python
   import logging
   logging.basicConfig(level=logging.INFO)
   ```

2. **Error Tracking**:

   - Consider Sentry for error monitoring
   - Set up health check endpoints

3. **Performance Monitoring**:
   - Monitor API response times
   - Track satellite data fetch performance

### Scaling Considerations

1. **Horizontal Scaling**:

   - Use load balancer for multiple backend instances
   - CDN for frontend static assets

2. **Caching**:

   - Cache satellite data responses
   - Use Redis for session storage

3. **Database**:
   - Add database for persistent storage
   - Consider PostgreSQL with PostGIS for spatial data

### Backup & Recovery

1. **Data Backup**:

   - Regular backup of settlement data
   - Archive satellite data if storing locally

2. **Code Backup**:
   - Git repository with proper branching
   - Automated deployments from main branch

### Maintenance

1. **Updates**:

   - Regular dependency updates
   - Monitor NASA API changes
   - Update satellite data sources

2. **Performance**:
   - Monitor API response times
   - Optimize heat map rendering
   - Cache frequently accessed data

### Cost Optimization

1. **API Usage**:

   - Cache NASA API responses
   - Implement request batching
   - Use appropriate refresh intervals

2. **Infrastructure**:
   - Use serverless for low traffic
   - Auto-scaling for variable loads
   - CDN for static assets

## Troubleshooting

### Common Issues

1. **CORS Errors**:

   - Check CORS configuration
   - Verify frontend/backend URLs

2. **API Timeouts**:

   - Increase timeout settings
   - Implement retry logic

3. **Memory Issues**:

   - Optimize data processing
   - Implement data pagination

4. **Deployment Failures**:
   - Check environment variables
   - Verify dependencies
   - Check port configurations

### Debug Mode

Enable debug mode for troubleshooting:

```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

Never enable debug mode in production!

---

For hackathon demo, local development setup is sufficient. For production use, implement security, monitoring, and scaling considerations above.
