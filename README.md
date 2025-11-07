# Marketing Agents

An AI-powered marketing automation platform that helps generate and manage blog content, analyze competitors, and optimize your content strategy.

## 🚀 Features

### 1. Project & Website Analysis
- Automatically analyzes your website to understand your business, target audience, and content strategy
- Extracts key information like features, target audience, pain points, and product usage
- Provides a comprehensive project dashboard to manage your marketing efforts

### 2. AI-Powered Content Generation
- Generates SEO-optimized blog post titles and content
- Supports different content types (educational, promotional)
- Allows user feedback on title suggestions to improve future recommendations
- Automatic content submission to your CMS (WordPress, Ghost, etc.)

### 3. Competitor Analysis
- Identifies and analyzes competitors in your market
- Provides detailed SWOT analysis
- Extracts competitor features, benefits, and pricing strategies
- Compares your offering against competitors

### 4. Keyword Research & Management
- Tracks keyword performance metrics (volume, CPC, competition)
- Shows historical search trends
- Manages focus keywords for content strategy
- Integrates with Google Keyword Planner

### 5. Pricing Strategy Optimization
- Analyzes your pricing page structure
- Provides AI-powered pricing strategy recommendations
- Uses proven frameworks for value-based pricing

## 🛠 Tech Stack

- **Backend**: Django + Django Ninja API
- **Frontend**: StimulusJS + TailwindCSS
- **Database**: PostgreSQL
- **Task Queue**: Django-Q2
- **AI Integration**: Google Gemini API
- **Content Extraction**: Jina Reader API
- **Authentication**: django-allauth
- **Payment Processing**: Stripe
- **Hosting**: CapRover
- **Monitoring**: Sentry + OpenTelemetry

## 🏗 Project Structure

```
.
├── ai_blog_bot/          # Django project settings
├── core/                 # Main application logic
│   ├── agents/          # AI agent implementations
│   ├── api/             # API endpoints & schemas
│   ├── models/          # Database models
│   └── tasks/           # Background tasks
├── frontend/            # Frontend assets
│   ├── src/            # JavaScript/Stimulus controllers
│   ├── styles/         # CSS/Tailwind styles
│   └── templates/      # HTML templates
└── docs/               # Documentation
```

## 💻 Development

1. Clone the repository
2. Install dependencies:
```bash
poetry install
npm install
```

3. Set up environment variables:
```bash
cp .env.example .env
# Update the variables in .env
```

4. Run migrations:
```bash
poetry run python manage.py migrate
```

5. Start development servers:
```bash
npm run start  # For frontend assets
poetry run python manage.py runserver  # For Django
```

## 🔑 Required Environment Variables

- `SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode flag
- `ALLOWED_HOSTS`: Allowed hosts list
- `DATABASE_URL`: Database connection string
- `JINA_READER_API_KEY`: Jina Reader API key
- `STRIPE_*`: Stripe API keys and webhook secrets
- `POSTHOG_API_KEY`: PostHog analytics key
- `SENTRY_DSN`: Sentry error tracking

## 📝 License

[MIT License](LICENSE)

## 👤 Author

Built by [Rohit J](https://rohitcodespace.com/)