# 🎬 YouTube Channel Manager Pro

A comprehensive web application for YouTube channel automation, AI-powered content generation, and monetization tracking.

## 🚀 Features

### Content Generation
- **AI Script Generation** - Generate video scripts using GPT-4
- **Title & Description Generator** - Create SEO-optimized titles and descriptions
- **Thumbnail Designer** - AI-powered thumbnail suggestions
- **Tag Generator** - Auto-generate relevant tags for better discoverability

### Channel Analytics
- **Real-time Dashboard** - View channel statistics in real-time
- **Performance Metrics** - Track views, watch time, subscribers
- **Audience Insights** - Understand your audience demographics
- **Traffic Sources** - See where your views come from

### Monetization Tracking
- **Revenue Dashboard** - Real-time earnings tracking
- **AdSense Integration** - Monitor CPM and RPM
- **Earnings Forecast** - Predict future earnings
- **Payment History** - Track all payments

### Video Management
- **Batch Upload** - Upload multiple videos at once
- **Scheduling** - Schedule videos for optimal posting times
- **Metadata Management** - Edit titles, descriptions, tags
- **Playlist Management** - Organize videos into playlists

### Automation
- **Auto-Upload** - Automatically upload generated content
- **Comment Moderation** - Filter and manage comments
- **Response Templates** - Quick reply to common comments
- **Analytics Export** - Download reports and analytics

## 📋 Prerequisites

### Required
- **Google Account** with YouTube Channel
- **Python 3.9+**
- **Node.js 16+**
- **PostgreSQL 12+**
- **Docker & Docker Compose** (optional but recommended)

### API Keys Needed
1. **YouTube Data API v3** - [Get it here](https://console.cloud.google.com)
2. **OpenAI API Key** - [Get it here](https://platform.openai.com/api-keys)
3. **Google AdSense API** (optional) - For monetization tracking

## 🛠️ Installation

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/akhtarkalya/youtube-channel-manager.git
cd youtube-channel-manager

# Checkout development branch
git checkout dev/complete-application

# Create environment file
cp .env.example .env

# Edit .env with your API keys
nano .env

# Start the application
docker-compose up --build
```

Application will be available at `http://localhost:3000`

### Option 2: Local Development

#### Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env with your API keys
nano .env

# Run migrations
alembic upgrade head

# Start backend server
uvicorn app.main:app --reload --port 8000
```

#### Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Start development server
npm start
```

## 📚 Getting API Keys

### YouTube API Key

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project
3. Enable "YouTube Data API v3"
4. Create OAuth 2.0 credentials (Desktop application)
5. Download the credentials JSON
6. Add to your `.env` file

### OpenAI API Key

1. Sign up at [OpenAI Platform](https://platform.openai.com)
2. Go to API keys section
3. Create new API key
4. Add to your `.env` file

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```env
# YouTube API
YOUTUBE_API_KEY=your_youtube_api_key
YOUTUBE_CLIENT_ID=your_client_id
YOUTUBE_CLIENT_SECRET=your_client_secret
YOUTUBE_CHANNEL_ID=your_channel_id

# OpenAI
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/youtube_manager

# Backend
BACKEND_URL=http://localhost:8000
BACKEND_PORT=8000

# Frontend
FRONTEND_URL=http://localhost:3000
FRONTEND_PORT=3000

# Security
SECRET_KEY=your_secret_key_here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Environment
ENVIRONMENT=development
DEBUG=True

# Redis (optional, for caching)
REDIS_URL=redis://localhost:6379
```

## 🚀 API Endpoints

### Authentication
- `POST /api/auth/login` - Login with credentials
- `POST /api/auth/register` - Register new account
- `POST /api/auth/logout` - Logout
- `POST /api/auth/refresh-token` - Refresh access token

### YouTube Integration
- `GET /api/youtube/channel` - Get channel info
- `GET /api/youtube/videos` - List videos
- `POST /api/youtube/upload` - Upload video
- `GET /api/youtube/analytics` - Get channel analytics

### Content Generation
- `POST /api/content/generate-script` - Generate video script
- `POST /api/content/generate-title` - Generate video title
- `POST /api/content/generate-description` - Generate description
- `POST /api/content/generate-tags` - Generate tags
- `POST /api/content/generate-thumbnail` - Suggest thumbnail

### Analytics
- `GET /api/analytics/dashboard` - Get dashboard data
- `GET /api/analytics/performance` - Performance metrics
- `GET /api/analytics/audience` - Audience insights
- `GET /api/analytics/traffic` - Traffic sources

### Monetization
- `GET /api/monetization/dashboard` - Monetization overview
- `GET /api/monetization/earnings` - Earnings data
- `GET /api/monetization/forecast` - Earnings forecast
- `GET /api/monetization/payments` - Payment history

## 📁 Project Structure

```
youtube-channel-manager/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── constants.py
│   │   ├── api/
│   │   │   ├── routes/
│   │   │   │   ├── auth.py
│   │   │   │   ├── youtube.py
│   │   │   │   ├── content.py
│   │   │   │   ├── analytics.py
│   │   │   │   └── monetization.py
│   │   │   └── dependencies.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── video.py
│   │   │   ├── analytics.py
│   │   │   └── monetization.py
│   │   ├── schemas/
│   │   │   ├── user.py
│   │   │   ├── video.py
│   │   │   └── content.py
│   │   ├── services/
│   │   │   ├── youtube_service.py
│   │   │   ├── openai_service.py
│   │   │   ├── analytics_service.py
│   │   │   └── monetization_service.py
│   │   ├── tasks/
│   │   │   ├── celery_app.py
│   │   │   └── tasks.py
│   │   └── db/
│   │       ├── database.py
│   │       └── session.py
│   ├── alembic/
│   │   ├── versions/
│   │   ├── env.py
│   │   └── script.py.mako
│   ├── requirements.txt
│   ├── .env.example
│   ├── Dockerfile
│   └── main.py
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Dashboard.tsx
│   │   │   ├── Analytics.tsx
│   │   │   ├── ContentCreator.tsx
│   │   │   ├── Monetization.tsx
│   │   │   ├── Videos.tsx
│   │   │   ├── Settings.tsx
│   │   │   └── Login.tsx
│   │   ├── components/
│   │   │   ├── Navbar.tsx
│   │   │   ├── Sidebar.tsx
│   │   │   ├── Card.tsx
│   │   │   ├── Chart.tsx
│   │   │   └── Modal.tsx
│   │   ├── services/
│   │   │   ├── api.ts
│   │   │   ├── youtube.ts
│   │   │   └── auth.ts
│   │   ├── hooks/
│   │   │   ├── useAuth.ts
│   │   │   ├── useAnalytics.ts
│   │   │   └── useFetch.ts
│   │   ├── context/
│   │   │   └── AuthContext.tsx
│   │   ├── styles/
│   │   │   └── tailwind.css
│   │   ├── App.tsx
│   │   └── index.tsx
│   ├── public/
│   ├── package.json
│   ├── tsconfig.json
│   ├── .env.example
│   └── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
```

## 🔄 Workflow

1. **Connect YouTube Channel**
   - Login with YouTube credentials
   - Grant permissions to the application
   - Select channel to manage

2. **Generate Content**
   - Choose content type (script, title, description)
   - Provide topic or keywords
   - AI generates suggestions
   - Edit and refine content

3. **Upload & Schedule**
   - Upload video file
   - Add generated metadata
   - Set upload schedule
   - Publish or schedule for later

4. **Monitor Analytics**
   - View real-time statistics
   - Track earnings
   - Analyze audience
   - Optimize content

## 🐛 Troubleshooting

### Common Issues

**Issue: YouTube API Authentication Failed**
- Verify API key is correct
- Check if YouTube Data API v3 is enabled
- Ensure credentials have correct permissions

**Issue: Database Connection Error**
- Verify PostgreSQL is running
- Check DATABASE_URL is correct
- Run migrations: `alembic upgrade head`

**Issue: Frontend can't connect to backend**
- Check BACKEND_URL in frontend .env
- Verify backend is running on correct port
- Check CORS settings in backend

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check existing documentation
- Review error logs

## 📄 License

MIT License - feel free to use for personal or commercial projects

## 🙏 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

**Made with ❤️ for content creators**
