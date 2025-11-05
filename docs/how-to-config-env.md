<!-- mailgun -->

# 📧 Mailgun Integration Setup for Django (Using django-anymail)

To get started, go to the <a href="https://www.mailgun.com" target="_blank">Mailgun.com</a> to sign up, where you can find your API Key and sandbox domain for testing before you register and verify a custom domain (e.g., example.com).

---

## 🚀 1. Installation

Install the necessary packages: `django-anymail` and the recommended Mailgun-specific libraries.

```bash
# settings.py
# --- Mailgun Settings ---

ANYMAIL = {
    "MAILGUN_API_KEY": "your_private_api_key_xxxxxxxxxxxxxxxxxxxxxx", 
    "MAILGUN_SENDER_DOMAIN": "sandboxxxxxxxxxxxxxxxxxxxxxxxxxxxx.mailgun.org", 
}

# It MUST use your configured MAILGUN_SENDER_DOMAIN for testing.
DEFAULT_FROM_EMAIL = f"Support Team <postmaster@{ANYMAIL['MAILGUN_SENDER_DOMAIN']}>"
```


# 🔥 Logfire (Observability) Integration Setup

This step ensures your application can send logs and traces to Logfire for monitoring. To get started, go to the **<a href="https://pydantic.dev/logfire" target="_blank">Logfire Documentation</a>** to learn more, then sign up, create a project, and find your unique **Token** in the project settings.

**⚠️ ACTION REQUIRED:** You must copy your unique **Api Token** from the Logfire dashboard after creating a project.

```bash
LOGFIRE_TOKEN=your_unique_logfire_write_token_here_xxxxxxxxxxxxx
```

### 📨 Buttondown Newsletter Integration

This project automatically adds new users to our Buttondown newsletter when they confirm their email or sign up via social login.

#### How to get your Buttondown API key
1. Go to [https://buttondown.email](https://buttondown.email) and log in.
2. In your **Buttondown dashboard**, open **Settings → API** (or **Integrations → API**).
3. Click **Generate API Token** and copy the key.
4. Add it to your project’s environment variables:
 ```bash
 BUTTONDOWN_API_KEY=your_api_key_here
```

### 📊 PostHog Analytics Integration

This project uses [PostHog](https://posthog.com/) for product analytics, user behavior tracking, and event monitoring.  
PostHog helps analyze how users interact with the platform.

#### How it works
- Send analytics events to your PostHog workspace using the PostHog API.
- These events can be used to build funnels, retention charts, heatmaps, and more.
- Configuration values are read from environment variables defined in `.env`.
```bash
POSTHOG_API_KEY=<your_posthog_project_api_key>
POSTHOG_HOST=https://us.i.posthog.com
```

### 📖 Jina Reader API Integration

This project uses [Jina Reader](https://jina.ai/reader) to fetch and summarize web content, articles, or documents from URLs.

#### How it works
- When given a URL, the backend calls the **Jina Reader API** to retrieve structured text content.
- This avoids dealing with complex HTML parsing or inconsistent site layouts.
- The API key is stored securely in your environment variables.
```bash
JINA_READER_API_KEY=<your_jina_api_key>
```

### ⚠️ Sentry Error Tracking Integration

This project uses [Sentry](https://sentry.io/) for real-time error tracking and performance monitoring.

#### How it works
- When an error occurs, it’s automatically reported to your Sentry dashboard.
- The `SENTRY_DSN` (Data Source Name) acts as the unique connection string linking your app to your Sentry project.
- It contains your organization ID, project ID, and authentication token.

#### Required environment variable
```bash
SENTRY_DSN="https://85453822cdf5025867b70054a71b53f9@o4510272254705664.ingest.us.sentry.io/4510272490307584"
```


### 🔑 GitHub OAuth Integration

This project supports **GitHub login and authentication** using **OAuth 2.0**.  
The GitHub Client ID and Secret are used to securely authenticate users who log in with their GitHub accounts via Django Allauth or another OAuth library.

#### How it works
- When a user clicks “Sign in with GitHub,” they are redirected to GitHub’s OAuth consent screen.
- GitHub verifies the user and returns an authorization code.
- The app exchanges that code for an **access token** using your `GITHUB_CLIENT_ID` and `GITHUB_CLIENT_SECRET`.
- These credentials should always be stored securely in environment variables — never committed to code.

#### Required environment variables
```bash
GITHUB_CLIENT_ID=<your_github_oauth_client_id>
GITHUB_CLIENT_SECRET=<your_github_oauth_client_secret>
```

### 🤖 Gemini LLM API Integration

This project uses **Google Gemini** as the Large Language Model (LLM) to power generative AI features such as chat, summarization, and text analysis.  
The `GEMINI_API_KEY` allows the application to securely communicate with Google’s **Gemini API**.

#### How it works
- The backend sends user prompts along with context to the Gemini API endpoint.
- Gemini processes the input and returns a structured response.

#### Required environment variable
```bash
GEMINI_API_KEY=<your_gemini_api_key>
```

### 🔍 Keywords Everywhere API Integration

This project integrates Keywords Everywhere to fetch real-time keyword analytics such as search volume, CPC (Cost Per Click), and SEO competition metrics.
The KEYWORDS_EVERYWHERE_API_KEY enables authenticated access to the Keywords Everywhere API.

### How it works

- The backend makes API calls to the Keywords Everywhere endpoint using the API key.
- The API responds with keyword metrics and related search data.
- This data is used for keyword trend analysis or SEO optimization in the app.

#### Required environment variable
```bash
KEYWORDS_EVERYWHERE_API_KEY=<your_gemini_api_key>
```



### 💳 Stripe Payment Integration

This project uses Stripe to handle payments, subscriptions, and billing management.
The following environment variables configure the connection between your Django backend and Stripe’s API via dj-stripe.

How it works

STRIPE_TEST_SECRET_KEY is the backend key used for API calls to Stripe (in test mode).
DJSTRIPE_WEBHOOK_SECRET verifies incoming Stripe webhook events to ensure they originate from Stripe.

Required environment variables
STRIPE_PUBLISHABLE_KEY=<your_stripe_publishable_key>
STRIPE_TEST_SECRET_KEY=<your_stripe_test_secret_key>
DJSTRIPE_WEBHOOK_SECRET=<your_stripe_webhook_secret>

🪄 How to get these keys

1. Go to your Stripe Dashboard.
2. Copy the Publishable key and Secret key — use the test mode keys for development.
3. Install and log in to the Stripe CLI:
```bash
stripe login
```
4. Create a webhook endpoint for local development:
```bash
stripe listen --forward-to localhost:8000/stripe/webhook/
```
5. After running this, Stripe will display a Webhook signing secret — copy it and set it as:
```bash
DJSTRIPE_WEBHOOK_SECRET=<your_webhook_signing_secret>
```

### ⚙️ Product Configuration (Important)

To ensure payments and subscriptions work correctly:
- In the Stripe Dashboard, create your Products and Pricing Plans under Billing → Products.
- In your backend (Django admin or database), make sure these products and prices are synced with dj-stripe by running:
```bash
python manage.py djstripe_sync_models
```


### 🗄️ AWS S3 / MinIO Storage Configuration

This project uses AWS S3-compatible object storage (via MinIO) for storing and serving media files such as user uploads, images, or documents.
MinIO provides an S3-compatible API that works seamlessly with Django’s storages backend.

Required environment variables
```bash
AWS_S3_ENDPOINT_URL=
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
```
🧰 Setup Instructions

1. Install and run MinIO locally using docker (for development):
```bash
docker run -p 9000:9000 -p 9090:9090 \
  -e MINIO_ROOT_USER=minioadmin \
  -e MINIO_ROOT_PASSWORD=minioadmin \
  quay.io/minio/minio server /data --console-address ":9090"
```

2. Visit the MinIO Console at http://localhost:9090.
3. Log in using Username and Password
4. Create a new Bucket (e.g., media or uploads).
5. In your Django settings, ensure the storage backend points to your MinIO endpoint, using the credentials defined above.
6. You can later switch to AWS S3, DigitalOcean Spaces, or another S3-compatible provider by just updating these environment variables.