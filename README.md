# ⚽️ Tip Genius V3.2.0

AI-powered soccer match predictions with a modern, responsive web interface.

## Overview

Tip Genius combines the power of Large Language Models (LLMs) with real-world odds data to generate informed soccer match predictions. The project features a clean, responsive web interface that displays predictions for various soccer leagues including the Premier League, Bundesliga, La Liga and UEFA Champions League.

![Tip Genius iOS PWA](/.github/assets/screenshot_ios_pwa.png)

`Mobile Progressive Web App running on iOS (showing dark mode / predictions / LLM picker)`

## LLM Integration

Tip Genius leverages LLMs to generate match predictions by analyzing odds data and applying domain knowledge. The project uses a lightweight approach with direct API calls instead of individual LLM libraries, minimizing dependencies while maintaining robust performance. This approach ensures sustainable operation while delivering quality predictions.

So far, the following LLM models have been successfully tested with Tip Genius:

- **Mistral Ministral 14B** (via Mistral AI) — disabled since November 2026, see below
- **Mistral Medium 3.5** (via Mistral AI) — no longer in the free tier, see below
- **OpenAI GPT-OSS 120b** (via OpenRouter)
- **NVIDIA Nemotron 3.5 Lightning** (free, via NVIDIA build.nvidia.com)
- **DeepSeek V4.1 Flash** (via OpenRouter)
- **Meta Llama 4 Maverick** (via DeepInfra)
- **Microsoft Phi-4** (via DeepInfra) — disabled in December 2026, see below
- **Google Gemma 4** (free, via Google AI Studio)
- **Anthropic Claude Haiku 4.5** (via OpenRouter)
- **xAI Grok 4.3** (via OpenRouter)

Please note that not all of these models are active at the same time — the
selection is configured in `src/tip_genius/cfg/tip_genius_config.yaml`.

DeepSeek's direct API returned HTTP 402 (insufficient balance) in December
2026. Tip Genius now routes the same V4.1 Flash model (December 14 snapshot)
through its existing OpenRouter key, with reasoning disabled and JSON mode
enabled. OpenRouter prefers lower-priced endpoints that support these request
parameters, with a price ceiling of $0.10 input / $0.40 output per million
tokens; if no eligible endpoint is available, the request fails rather than
using a more expensive one. The `Deepseek-Chat` provider key is unchanged, so
existing predictions and statistics remain under the same model.

DeepInfra is retiring `microsoft/phi-4` on 31 December 2026 and announced
that subsequent requests will be redirected to Gemma 4, which Tip Genius
already runs separately. [OpenRouter's Phi-4 listing](https://openrouter.ai/microsoft/phi-4)
also retires on that date. Phi-4 is disabled in advance to prevent incorrectly
attributed predictions. Its configuration, `Microsoft-Phi-Medium` identifier,
logo and historical statistics are retained; re-enable it only if an endpoint
serves genuine Phi-4 again. No replacement model is added.

Mistral's free tier no longer serves Mistral Medium or Small: since September
2026 they are provisioned at zero requests per minute
(`x-ratelimit-limit-req-minute: 0`), so every call returns HTTP 429. Tip Genius
therefore switched to Ministral 14B, which the free tier allowed at 30 requests
per minute. Since 27 November 2026 Ministral fails as well: every call returns
HTTP 402 (`billing_no_api_budget_configured`, "You need a subscription to access
this API"), so all Mistral models are disabled. The configuration stays in
`src/tip_genius/cfg/llm_config.yaml`; re-enabling Ministral needs a Mistral
subscription or API budget, the provider line in `tip_genius_config.yaml`, the
`MISTRAL_API_KEY` entry in the prediction workflow and `offered: true` in
`public/js/models.js`.

## Features

- 🎯 Match predictions using advanced LLMs
- 🌐 Clean, responsive web interface with dark mode support
- 📊 Real-time odds data integration
- 📈 Statistics page (`/dashboard`): how each AI model scores against simple baselines such as always backing the favourite 2:1, per league and season
- 🎮 Team logo integration with fuzzy name matching
- ⚡️ Fast, serverless architecture using Vercel
- 📱 Mobile-friendly design with PWA support
- 🎨 Modern UI with Tailwind CSS
- 🔄 Automated prediction updates via GitHub Actions
- 💾 Efficient data storage using Vercel KV (Redis)
- 🔢 Build-time version generation for deployment tracking

## Tech Stack

### Frontend

- HTML5 with semantic markup
- Vanilla JavaScript
- Tailwind CSS for styling
- Chart.js for the statistics page charts
- Service worker for the Progressive Web App (PWA): both pages open offline from stored copies, while online visitors always get the deployed files (network-first)
- Smart image caching and preloading system

### Backend

- Python 3.12+ for prediction generation
- Lightweight LLM integration via direct API calls (no heavy LLM libraries required)
- Fuzzy team name matching for logo association
- GitHub Actions for automation

### Infrastructure

- Vercel for hosting and serverless functions
- Vercel KV Store for data persistence
- GitHub for version control and CI/CD

### Dependencies

The project intentionally maintains minimal dependencies:

- `polars`: Fast, parallel data processing
- `PyYAML`: Configuration management
- `requests`: HTTP client for API calls (instead of heavier LLM libraries)
- `python-slugify`: Consistent string normalization

This lightweight approach ensures:

- Easier updates and maintenance
- Faster deployment
- Better performance

## Development Tools

The project uses modern Python and frontend development tools for code quality and consistency:

### Python Development

- **uv**: Ultra-fast Python package manager replacing pip/conda
- **ruff**: Fast Python linter and formatter (replaces black, isort, pylint)
- **pyright**: Static type checker with standard strictness mode
- **pre-commit**: Git hooks for automated quality checks

### Frontend Development

- **prettier**: Code formatter for JavaScript, CSS, JSON, and YAML files
- **Tailwind CSS**: Utility-first CSS framework for styling

### Quality Assurance

- **Pre-commit hooks**: Automated checks for:
  - Python linting and formatting (ruff)
  - Type checking (pyright)
  - Frontend formatting (prettier)
  - Conventional commit message validation
  - File quality checks (trailing whitespace, YAML syntax)

### Development Commands

```bash
# Install Python dependencies
uv sync

# Install development dependencies
uv sync --group dev

# Install frontend dependencies
npm install

# Build frontend assets for production
npm run build

# Build CSS only
npm run build:css

# Generate build-time version file
npm run generate:version

# Watch CSS changes during development
npm run watch:css

# Run Python linting and formatting checks
uv run ruff check src/
uv run ruff format --check src/

# Run type checking
uv run pyright src/

# Run the JS tests (dashboard data layer, API routes, service worker)
npm test

# Check frontend formatting
npx prettier --check "public/**/*.{js,css,json}"

# Optional local autofix commands
uv run ruff check --fix src/
uv run ruff format src/
npx prettier --write "public/**/*.{js,css,json}" "api/**/*.js" "src/**/*.{yaml,yml}" ".github/**/*.yaml" "utils/**/*.py"

# Install pre-commit hooks
uv run pre-commit install
uv run pre-commit install --hook-type commit-msg
```

Unit tests (no network, Blob and KV mocked) run with `uv run pytest tests/unit`, the JS tests with `npm test` (Node's built-in test runner, no extra dependencies); the prediction workflow runs both.

### Generated Files

- Edit `src/css/styles.css`, not `public/css/tailwind.css`
- Treat `public/version.json` as a generated file created by `npm run generate:version` or `npm run build`

## Vercel Setup

Tip Genius is designed to run completely on Vercel's free tier:

1. **Project Configuration**:
   - Create a new project in Vercel and link to your GitHub repository
   - Set up a Vercel KV store (Redis) for data persistence
   - Optionally set up a private Vercel Blob store for the long-term archive (provides `BLOB_READ_WRITE_TOKEN`)
   - Configure all environment variables in project settings

2. **CI/CD Pipeline**:
   - Automatic deployments triggered by GitHub push events
   - Preview deployments for pull requests
   - GitHub Actions handle prediction generation while Vercel manages deployment
   - The `match-predictions.yaml` workflow runs on Tuesdays and Fridays at 03:00 UTC and also supports manual `workflow_dispatch` runs
   - The workflow runs repository quality checks before executing the prediction update job

3. **Environment Configuration**:
   - GitHub Actions uses repository secrets for API and KV credentials, and `BLOB_READ_WRITE_TOKEN` (Production and Preview environments) for the Blob archive
   - GitHub Actions uses repository variables for debug controls such as `DEBUG_MODE` and `DEBUG_PROCESSING_LIMIT`
   - Vercel needs the API route variables used by `api/predictions.js`: `KV_REST_API_URL`, `KV_REST_API_READ_ONLY_TOKEN`, and `KV_DEFAULT_KEY`; `api/stats.js` (the statistics page) uses the first two

4. **Monitoring**:
   - Access request logs and performance metrics in Vercel dashboard
   - Web Analytics available in free tier

## Local Development

### Prerequisites

- Python 3.12 or higher
- Vercel CLI
- Node.js and npm (latest LTS version)
- Vercel account and KV store setup

### Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/thg-muc/tip-genius.git
   cd tip-genius
   ```

2. Set up Python environment using uv:

   ```bash
   # Install uv (fast Python package manager)
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # Install project dependencies
   uv sync
   ```

3. Install frontend dependencies:

   ```bash
   npm install
   ```

4. Install Vercel CLI and login:

   ```bash
   npm i -g vercel
   vercel login
   ```

5. Configure environment variables:

   Use the checked-in example file as the starting point:

   ```bash
   cp .env.example .env.local
   ```

   Then edit `.env.local` with your actual credentials and local debug settings. The example file includes the full set of supported variables, including `DEBUG_PROCESSING_LIMIT`.

   For deployment:
   - Add API and KV credentials to GitHub Actions repository secrets, and `BLOB_READ_WRITE_TOKEN` to the Production and Preview environments for the Blob archive
   - Add debug controls such as `DEBUG_MODE` and `DEBUG_PROCESSING_LIMIT` to GitHub Actions repository variables
   - Add the API route variables required by Vercel (`KV_REST_API_URL`, `KV_REST_API_READ_ONLY_TOKEN`, `KV_DEFAULT_KEY`) to Vercel Environment Variables

### Running Locally

1. Start the development server:

   ```bash
   vercel dev
   ```

2. Open <http://localhost:3000> in your browser

If you are changing styles locally, run `npm run watch:css` in a separate terminal so `public/css/tailwind.css` stays in sync.

## Credits

- Team logos originally sourced from [football-logos](https://github.com/luukhopman/football-logos) (thanks for your great work 👍🏻)
- The `utils/process_team_logos.py` script can be used to automatically download and standardize all team logos from the repository

## License

This project is licensed under the **MIT License with Commons Clause**. Free for personal, educational, and research use. Commercial use requires permission.

See the [LICENSE](LICENSE) file for complete terms.

## Links

- [Live Website](https://tip-genius.vercel.app)
- [GitHub Repository](https://github.com/thg-muc/tip-genius)
- [Author's LinkedIn](http://linkedin.com/in/thomas-glanzer)
