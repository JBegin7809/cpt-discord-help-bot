# CPT Discord Help Bot

## Project Overview

CPT Discord Help Bot is a CPT 273 Process Automation project
for the Fall 2026 semester, developed by Jeff Begin and
Alan Crawford.

The project provides a Python-based Discord bot that communicates
with a locally hosted Large Language Model (LLM) through the
Ollama API to help students understand programming concepts
and course material.

Students can submit questions through authorized Discord channels
and receive educational explanations. The application uses a
custom Qwen-based AI model configured with educational guidelines
to support student learning rather than complete assignments
for students.

The application uses Docker Compose to manage the Discord bot
and Ollama containers, providing a consistent deployment
environment with persistent model storage and optional NVIDIA
GPU acceleration.

The project is designed to support future integration with
the school's locally hosted Ollama AI server when it becomes
available.

## Project Status

**Current Status:** Final review, documentation updates, and deployment validation.

**Planned Completion Date:** December 6, 2026

**Project Presentation:** December 10, 2026, at 10:00 AM.

Core application development and Docker integration have been completed.
The project uses a locally hosted Ollama model with a custom educational
system prompt.

All 80 automated checks have passed, including 68 Discord bot
checks and 12 Ollama client unit tests.

Final Docker deployment validation, live integration testing, and
documentation updates are in progress.

## Project Team

- Jeff Begin
- Alan Crawford

**Course:** CPT 273 – Process Automation  
**Semester:** Fall 2026

## Project Features

- Receive student questions through a designated Discord channel.
- Send questions to a locally hosted LLM through the Ollama API.
- Return educational responses to Discord.
- Explain programming concepts, syntax, and functions.
- Include error handling for Ollama connection failures and server errors.
- Maintain logs for troubleshooting.
- Protect Discord bot credentials and configuration settings using environment variables.
- Test mode for development without contacting the Ollama server.
- Automatic splitting of long Discord responses.
- Preserve Markdown formatting when splitting responses.
- Display a typing indicator while the AI processes questions.
- Configurable per-user request cooldown to prevent spam.
- Concurrent AI request protection to prevent server overload.
- Prevent overlapping AI requests from individual students.
- Automatically release active request slots after AI processing.
- Automated testing to verify bot functionality and error handling.
- Discord channel restrictions to limit AI requests to authorized channels.
- Built-in responses for common greetings and thank-you messages.
- Built-in help instructions using the `!ask help` command.
- Case-insensitive local responses with punctuation and whitespace handling.
- Local responses do not require an Ollama connection.
- Local responses remain available when AI request capacity is full.
- Custom Qwen-based AI model with educational guidelines.
- AI response validation for empty or invalid responses.
- Dedicated error handling for AI request timeouts.
- Filtering of messages from other Discord bots.
- Prevention of automatic Discord mentions in bot responses.
- Startup validation for missing or empty Discord bot tokens.
- Docker Compose deployment for the Discord bot and Ollama.
- Non-root execution of the Discord bot container.
- Read-only Discord bot container filesystem.
- Restricted container privileges.
- Docker build exclusions for sensitive configuration files.
- Ollama container health monitoring.
- Persistent storage for downloaded and customized AI models.
- Optional NVIDIA GPU acceleration.
- Automated unit testing of the Ollama client.

### Optional Features

If time permits, we would like to add support for different locally hosted models through Ollama and improve conversation handling.

## Technical Stack

- **Operating System:** Linux and Windows 11
- **Programming Language:** Python
- **Container Python Version:** Python 3.12
- **Discord Integration:** discord.py
- **LLM Integration:** Ollama API
- **AI Model:** Qwen-based model with a custom educational
  system prompt (`helpbot`)
- **HTTP Communication:** HTTPX
- **Environment Variables:** python-dotenv
- **Logging:** Python logging module
- **Automated Testing:** unittest and unittest.mock
- **Containerization:** Docker
- **Container Orchestration:** Docker Compose
- **Container Networking:** Private Docker network
- **Persistent Storage:** Docker named volume for Ollama models
- **GPU Acceleration:** Optional NVIDIA GPU support
- **Version Control:** Git and GitHub
- **Development Environment:** Visual Studio Code
- **Deployment:** Docker-based local deployment with future
  support for the school's local Ollama AI server.

## System Architecture

The CPT Discord Help Bot uses Docker Compose to manage two
containers: the Python Discord bot and the Ollama AI server.

```mermaid
flowchart TD
    A[Student] <-->|Questions and responses| B[Discord Server]

    subgraph HOST["Docker Host"]
        subgraph NETWORK["Docker Network: llm_project_net"]
            C[Python Discord Bot]
            D[Ollama AI Server]
            E[Custom Helpbot Model]
            C <-->|Ollama API - Port 11434| D
            D <--> E
        end
        F[(Persistent Model Storage)]
        G[Custom Modelfile]
        H[Environment Configuration]
        D <--> F
        G -->|Model creation| D
        H --> C
    end

    B <-->|Discord API| C
```

### Application Components

- **Discord Server:** Provides the interface for students
  to submit questions and receive educational responses.
- **Python Discord Bot:** Processes commands, validates requests,
  manages cooldowns, and communicates with Ollama.
- **Ollama AI Server:** Hosts the locally running AI model
  and processes requests through the Ollama API.
- **Custom Helpbot Model:** Uses a Qwen-based model with a
  customized educational system prompt.
- **Docker Network:** Provides communication between
  the Discord bot and Ollama containers.
- **Persistent Model Storage:** Retains downloaded and
  customized AI models across container restarts.
- **Environment Configuration:** Supplies credentials and
  application settings without hardcoding sensitive information.

The Ollama API is not published to the host network by default.
AI processing occurs locally on the Docker host, while Discord
communication requires an internet connection.

The architecture also supports future integration with the
school's locally hosted Ollama AI server through configuration
changes.

## Configuration

The bot uses a `.env` file to manage credentials and
configuration settings. An `.env.example` file is provided
as a configuration template.

### Environment Variables

Copy the `.env.example` file to `.env` before configuring
the application.

The following example represents the default Docker
deployment configuration:

```env
DISCORD_TOKEN=
TEST_MODE=true
OLLAMA_HOST=http://project_ollama:11434/
OLLAMA_MODEL=helpbot
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
ALLOWED_CHANNEL_IDS=
```

| Variable | Default | Description |
| --- | --- | --- |
| `DISCORD_TOKEN` | None | Required Discord bot authentication token. |
| `TEST_MODE` | `true` | Enables simulated AI responses for testing. |
| `OLLAMA_HOST` | `http://project_ollama:11434/` | Ollama API address for Docker deployment. |
| `OLLAMA_MODEL` | `helpbot` | Custom educational Ollama model. |
| `REQUEST_COOLDOWN` | `10` | Minimum time between user requests in seconds. |
| `MAX_CONCURRENT_REQUESTS` | `1` | Maximum number of simultaneous AI requests. |
| `ALLOWED_CHANNEL_IDS` | None | Comma-separated authorized Discord channel IDs. |

### Operating Modes

**Test Mode (`TEST_MODE=true`)**

- Returns simulated AI responses.
- Does not require a running Ollama model.
- Bypasses Discord channel restrictions.
- Bypasses concurrent request protection.
- Retains per-user cooldown enforcement.
- Requires a valid Discord token when running the live bot.

**Production Mode (`TEST_MODE=false`)**

- Sends AI requests to the configured Ollama server.
- Requires an available Ollama model.
- Enforces authorized Discord channel restrictions.
- Enforces request cooldowns and concurrent request limits.

### Configuration Security

- Never commit the `.env` file to GitHub.
- Never share the Discord bot token.
- Use `.env.example` as the public configuration template.
- Sensitive environment files are excluded from Docker builds.
- Missing or whitespace-only Discord tokens cause the
  application to exit with error code `1`.
- Configure authorized channel IDs before enabling production mode.

### Discord Channel Restrictions

The bot supports restricting AI requests to designated Discord channels using the `ALLOWED_CHANNEL_IDS` environment variable.

Example configuration:

```env
ALLOWED_CHANNEL_IDS=123456789,987654321
```

- Supports one or multiple comma-separated Discord channel IDs.
- Automatically removes duplicate channel IDs.
- Ignores invalid channel IDs and records configuration warnings.
- Silently ignores requests from unauthorized channels.
- Prevents unauthorized requests from reaching Ollama or triggering user cooldowns.
- Rejects all channel requests in production mode if no valid channel IDs are configured.
- Bypasses channel restrictions when `TEST_MODE=true`.
- Environment configuration changes require the bot
  container to be recreated when using Docker.
- For a local Python installation, restart the bot
  process after changing the environment configuration.

  Apply environment configuration changes in Docker:

```bash
docker compose up -d --force-recreate bot
```

Replace the example channel IDs with the actual authorized Discord channel IDs before deployment.

### Request Cooldown

The bot limits how frequently individual students can
submit questions.

`REQUEST_COOLDOWN=10`

- The default cooldown is 10 seconds.
- Each student has an independent cooldown.
- Rejected requests do not reset the cooldown.
- Invalid or missing values default to 10 seconds.
- Setting the value to 0 disables the cooldown.

### Concurrent Request Protection

The bot limits the number of simultaneous AI requests
to prevent overloading the Ollama server.

`MAX_CONCURRENT_REQUESTS=1`

- The default limit is one simultaneous AI request.
- Students cannot submit overlapping AI requests.
- Requests exceeding the configured limit are rejected.
- Rejected requests do not trigger a new cooldown.
- Active request slots are automatically released after
  successful, failed, or empty AI responses.
- Invalid or missing configuration values default to 1.
- Concurrent request protection is bypassed in test mode.

## Quick Start

### Prerequisites

- Git
- Docker Engine or Docker Desktop
- Docker Compose
- A configured Discord application and bot token
- Sufficient system memory and storage for the Qwen AI model
- Internet access for Discord communication and initial model downloads

### 1. Clone the Repository

```bash
git clone https://github.com/JBegin7809/cpt-discord-help-bot.git
cd cpt-discord-help-bot
```

### 2. Configure Environment Variables

For Linux:

```bash
cp .env.example .env
```

For Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Edit the `.env` file and configure the Discord bot token,
authorized channel IDs, and application settings.

### 3. Validate the Docker Configuration

```bash
docker compose config --quiet
```

### 4. Start the Ollama Container

```bash
docker compose up -d project_ollama
```

Verify the container status:

```bash
docker compose ps
```

### 5. Download the Base AI Model

```bash
docker compose exec project_ollama ollama pull qwen3.5:9b
```

### 6. Create the Custom Helpbot Model

```bash
docker compose exec project_ollama ollama create helpbot -f /modelfiles/helpbot_modelfile.txt
```

Verify that the custom model is available:

```bash
docker compose exec project_ollama ollama list
```

### 7. Build and Start the Discord Bot

```bash
docker compose up -d --build bot
```

### 8. Monitor Application Logs

```bash
docker compose logs -f bot
```

### 9. Test the Discord Bot

Submit a question in Discord:

```text
!ask What is Python?
```

Initially, use `TEST_MODE=true` to verify Discord communication.
After confirming that the Ollama model is available and authorized
channel IDs are configured, set `TEST_MODE=false` in the `.env` file.

Apply the updated configuration:

```bash
docker compose up -d --force-recreate bot
```

### 10. Stop the Application

```bash
docker compose down
```

The downloaded AI models are retained in the persistent Docker volume.

For detailed installation instructions, optional NVIDIA GPU
configuration, security recommendations, and troubleshooting,
refer to the [Deployment Guide](docs/deployment-guide.md).

## Automated Testing

The project includes automated tests for the Discord bot
and Ollama client. These tests use simulated Discord messages
and mocked AI responses without requiring a live Discord
connection or running Ollama server.

### Test Environment Setup

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate the virtual environment on Linux:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

### Discord Bot Tests

```bash
python test_bot.py
```

The Discord test suite validates:

- Command recognition and question processing.
- Empty question handling.
- Bot-message filtering.
- Local educational responses.
- Simulated AI integration.
- Long-message splitting.
- Markdown code block preservation.
- Request cooldown enforcement.
- Concurrent request protection.
- Authorized channel restrictions.
- Error handling and request cleanup.

### Ollama Client Tests

```bash
python -m unittest test_ollama_client.py -v
```

The Ollama test suite validates:

- Successful AI responses.
- Empty and invalid responses.
- Response whitespace handling.
- Missing model configuration.
- Connection failures.
- Request timeouts.
- Ollama API errors.
- Unexpected exceptions.

### Python Syntax Validation

```bash
python -m py_compile bot.py ollama_client.py test_bot.py test_ollama_client.py
```

### Dependency Validation

```bash
python -m pip check
```

### Automated Test Results

**Last validated:** December 5, 2026

| Validation | Result |
| --- | --- |
| Discord bot automated checks | 68/68 passed |
| Ollama client unit tests | 12/12 passed |
| Total automated checks | 80/80 passed |
| Automated test success rate | 100% |
| Python syntax validation | Passed |
| Dependency compatibility | Passed |
| Test-mode configuration independence | Passed |
| Missing Discord token validation | Passed |
| Whitespace-only token validation | Passed |
| Discord mention configuration | Passed |

### Testing Notes

Some automated tests intentionally generate warning messages,
error messages, and exception tracebacks to verify application
error handling. These messages are expected when the
corresponding tests pass.

Automated testing does not require starting the live Discord bot.

Final Docker deployment validation and live Discord integration
testing of the updated application remain pending.

## Project Documentation

The repository includes documentation to support installation,
configuration, deployment, testing, troubleshooting, and
long-term maintenance of the CPT Discord Help Bot.

- [Deployment Guide](docs/deployment-guide.md) - Instructions
  for installing, configuring, deploying, testing,
  troubleshooting, securing, and maintaining the application.

- [UVDesk Knowledgebase](docs/uvdesk-knowledgebase.md) - Support
  articles, knowledgebase setup instructions, troubleshooting
  guidance, and maintenance procedures for students,
  instructors, and administrators.

- [Development Log](docs/development-log.md) - Records project
  development, technical decisions, implementation changes,
  testing results, and known limitations.

- [Project Proposal](proposal.md) - Documents the original
  project objectives, requirements, scope, and development plan.

The documentation supports both Docker deployment and local
Python development and testing.

The UVDesk knowledgebase documentation is maintained within
the repository. Publication to a live UVDesk installation
remains subject to access and approval.

Future maintainers should update the documentation whenever
application functionality, configuration, security controls,
or deployment procedures change.

## Project Proposal

The completed project proposal is available in this repository:

[View Project Proposal](proposal.md)

## Project Timeline

| Phase | Dates | Description |
|---|---|---|
| 1 | Nov 8–14 | Research Ollama and available locally hosted LLM models, and plan the bot |
| 2 | Nov 15–21 | Develop the Discord bot and connect it to the Ollama API |
| 3 | Nov 22–24 | Configure and refine the LLM system prompt |
| 4 | Nov 25–29 | Test functionality and improve error handling |
| 5 | Nov 30–Dec 3 | Complete documentation and prepare presentation |
| 6 | Dec 4–6 | Final review, demonstration, and submission |

## Future Development

The CPT Discord Help Bot is designed to support future
maintenance, configuration changes, and continued development
by students and authorized administrators.

Potential future enhancements include:

- Support for additional locally hosted AI models through Ollama.
- Improved AI response accuracy and educational guidance.
- Expanded automated testing and integration testing.
- Improved resource monitoring and performance reporting.
- Automated Docker deployment validation.
- Automated log rotation and retention.
- Improved configuration validation.
- Expanded UVDesk knowledgebase articles.
- Additional Discord commands and educational features.
- Improved handling of concurrent AI requests.
- Dependency and Docker image version management.

### Outstanding Deployment Validation

The following activities remain pending:

- Final Docker deployment and security validation.
- Custom Ollama model recreation and testing.
- Final live Discord integration testing.
- AI response accuracy and performance evaluation.
- Production channel restriction and concurrency validation.
- Deployment approval for the intended school environment.

Future enhancements are not part of the currently verified
application functionality and should be evaluated before
implementation.

## Important Notice

The CPT Discord Help Bot is a student-developed educational
application intended to support learning.

- AI-generated information may be inaccurate or incomplete.
- Students should verify responses against course materials
  and instructor guidance.
- The bot is intended to assist students with understanding
  concepts rather than completing graded assignments.
- Users should not submit personal information, passwords,
  authentication tokens, or other sensitive information.
- Administrators should review security and configuration
  settings before deploying the application.
- Deployment within the school's production environment
  is subject to instructor and institutional approval.

Although AI processing occurs locally through Ollama,
messages are transmitted through Discord's online services.

---

## Original Instructor Template Instructions

The following instructions were provided with the original
CPT Project Proposal Template and are retained for reference.

---

# Technical Project Proposal Template

This repository contains the required materials for submitting a project proposal
for upper-level Computer Technology courses and Capstone projects.

## Purpose
This proposal is used to:
- Evaluate project fit and scope
- Assess technical readiness
- Approve or redirect project direction before implementation begins

## Instructions
1. **Fork this repository** - please name it what you intend on naming your final project as **this will be your project repository**.  You can make this private if you'd like, but you'll need to invite at least myself to it.
3. Complete the `proposal.md` file.
4. Commit all changes with clear commit messages
5. Submit the repository URL via Brightspace if part of an assignment, or send it to me via email or discord message if you are undertaking this for extra credit.
6. **Do not get started on this project until your proposal has been approved!**

> Proposals are evaluated on clarity, feasibility, technical understanding, and planning.  While ambition is certainly a factor you need to demonstrate you have the understanding and capacity to complete the project!

## Notes
- This proposal is considered a *living document* until approval
- Once approved, scope changes require instructor review as while this readme SHOULD be updated your proposal will live with your final repository in perpetuity!
