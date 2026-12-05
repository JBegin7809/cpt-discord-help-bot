# CPT Discord Help Bot - Deployment Guide

## 1. Introduction

This guide provides instructions for installing, configuring,
deploying, testing, securing, and maintaining the CPT Discord
Help Bot.

The CPT Discord Help Bot is a student-developed educational
application created for the Fall 2026 CPT 273 Process Automation
course at Central Maine Community College.

The bot allows students to submit questions through authorized
Discord channels and receive educational assistance from a
locally hosted AI model using Ollama.

The application uses a custom Qwen-based model named `helpbot`,
configured with educational guidelines to support student
learning.

The recommended deployment method uses Docker Compose to manage
the Python Discord bot and Ollama containers.

The deployment architecture includes:

- Docker-based application deployment.
- Dedicated Docker networking.
- Persistent AI model storage.
- Optional NVIDIA GPU acceleration.
- Environment-based application configuration.
- Restricted Discord bot container privileges.
- Automated application testing.
- Logging, security, and maintenance procedures.

The application is designed to support future integration with
the school's locally hosted Ollama AI server.

This guide is intended for instructors, system administrators,
and future student developers responsible for deploying,
maintaining, and expanding the application.

Although AI processing occurs locally through Ollama,
internet connectivity is required for Discord communication.

## 2. Required Technologies

| Technology | Version or Configuration | Purpose |
| --- | --- | --- |
| Python | 3.12 in Docker; 3.13 used for local development | Runs the bot application |
| Git | Current supported version | Downloads and updates the project repository |
| GitHub | Project repository | Hosts source code and documentation |
| Discord | Online service | Provides the student interaction interface |
| Discord Developer Portal | Online service | Registers and configures the Discord bot |
| discord.py | 2.7.1 | Handles Discord communication |
| Ollama Python Library | 0.6.3 | Communicates with the Ollama API |
| Ollama Server | Docker image | Hosts and runs the local AI model |
| Qwen | qwen3.5:9b | Provides the base AI model |
| Helpbot | Custom Ollama model | Provides educational AI responses |
| python-dotenv | 1.2.4 | Loads environment configuration variables |
| HTTPX | 0.28.1 | Supports HTTP communication and error handling |
| Docker | Current supported version | Runs the Discord bot and Ollama containers |
| Docker Compose | Version 2 | Configures and manages the containers |
| Docker Network | llm_project_net | Provides container communication |
| Docker Volume | ollama-data | Provides persistent AI model storage |
| Python Virtual Environment | venv | Isolates local development dependencies |
| unittest | Python standard library | Provides automated application testing |
| unittest.mock | Python standard library | Simulates external application dependencies |
| NVIDIA GPU Support | Optional | Provides hardware acceleration for AI processing |

### 2.1 Docker Deployment

Docker is the recommended deployment method. Python and the
required application dependencies are installed automatically
inside the Discord bot container during the Docker build.

A separate Python installation on the host is not required
when deploying exclusively through Docker.

### 2.2 Local Development and Testing

A local Python installation and virtual environment are
recommended for application development, debugging, and
automated testing outside Docker.

Visual Studio Code is the recommended development environment.

### 2.3 Dependency Management

Python package versions are specified in the `requirements.txt`
file to maintain consistent application dependencies.

The Discord bot container uses the `python:3.12-slim` base image.

The Ollama container currently uses the `ollama/ollama:latest`
image. Administrators should review and test image updates
before applying them to an operational deployment.

NVIDIA GPU acceleration is optional and is configured through
the `compose.gpu.yaml` override file. The default Docker Compose
configuration supports CPU-based deployment.

## 3. System Requirements

### 3.1 Host System Requirements

- Windows 11 or a supported Linux operating system.
- 64-bit processor with virtualization support where required.
- Docker Engine or Docker Desktop.
- Docker Compose Version 2.
- Git for downloading and updating the project.
- Internet connectivity for Discord communication and initial
  software and model downloads.
- Access to a Discord server with permission to install applications.

### 3.2 Recommended Hardware

The following hardware specifications are planning recommendations
for running the Qwen 9B model and Discord bot on the same host.

| Component | Suggested Starting Configuration | Recommended |
| --- | --- | --- |
| Processor | 4 CPU cores | 8 or more CPU cores |
| System Memory | 16 GB RAM | 32 GB RAM or more |
| Available Storage | 20 GB | 40 GB or more |
| GPU | Not required | Compatible NVIDIA GPU |
| GPU Memory | Not applicable for CPU deployment | 12 GB VRAM or more |

Actual resource requirements depend on the model configuration,
context length, concurrent requests, operating system, and
available hardware.

### 3.3 CPU-Based Deployment

The default `compose.yaml` configuration supports deployment
without a dedicated GPU.

CPU-based deployment is suitable for development, testing,
and environments where GPU acceleration is unavailable.

AI response times may be significantly longer when processing
requests using only the CPU.

### 3.4 Optional NVIDIA GPU Acceleration

GPU-based deployment requires:

- A compatible NVIDIA graphics card.
- Supported NVIDIA graphics drivers.
- NVIDIA Container Toolkit on supported Linux hosts.
- WSL 2 and compatible NVIDIA GPU support when using
  Docker Desktop on Windows.
- Sufficient GPU memory for the selected AI model.

GPU acceleration is enabled using the optional
`compose.gpu.yaml` configuration file.

GPU acceleration is not required for standard application operation.

### 3.5 Local Development Requirements

Developers running the application or automated tests outside
Docker should have:

- Python 3.12 or 3.13.
- Python virtual environment support.
- pip package manager.
- Git.
- Visual Studio Code or another suitable development environment.
- Python dependencies installed from `requirements.txt`.

Automated tests do not require a running Discord bot,
Ollama server, or dedicated GPU.

### 3.6 Network Requirements

- Outbound internet access for Discord communication.
- Network access for downloading Docker images and AI models.
- Docker bridge network communication between the Discord
  bot and Ollama containers.
- Access to the Ollama API on port 11434 within the Docker network.

The default Docker configuration does not publish the Ollama
API port to the host network.

The Discord bot and Ollama server may operate on the same
computer or separate network-accessible systems.

Future deployment using the school's local AI server will
require appropriate network access and Ollama configuration.

### 3.7 Persistent Storage

The Docker named volume `ollama-data` stores downloaded
and customized AI models.

This volume allows AI models to remain available after
container restarts, rebuilds, and normal application shutdowns.

Administrators should monitor available disk space and avoid
removing the persistent volume unless model deletion is intended.

## 4. Discord Server Setup

The bot requires access to a Discord server where students can submit questions.

### 4.1 Create a Discord Server

If an existing Discord server is available, skip this section.

1. Open the Discord desktop application or website.
2. Click the Add a Server (+) button.
3. Select Create My Own.
4. Enter a name for the server.
5. Click Create.

### 4.2 Register a Discord Application

1. Navigate to the [Discord Developer Portal](https://discord.com/developers/applications).
2. Sign in using a Discord account.
3. Click New Application.
4. Enter an application name, such as `CPT Help Bot`.
5. Accept the applicable terms and conditions.
6. Click Create.
7. Verify that the application appears in the Developer Portal.

**Note:** Discord does not allow the word "Discord" in the application name. The application name does not need to match the project or repository name.

### 4.3 Configure Gateway Intents

1. Select the newly created application in the Discord Developer Portal.
2. Select Bot from the navigation menu.
3. Locate the Privileged Gateway Intents section.
4. Configure the following settings:

| Gateway Intent | Setting |
|---|---|
| Presence Intent | Disabled |
| Server Members Intent | Disabled |
| Message Content Intent | Enabled |

5. Save the changes.

Message Content Intent is required because the bot reads student questions submitted through the `!ask` command.

The remaining privileged gateway intents are not required for the current implementation.

### 4.4 Configure Installation Settings

1. Select Installation from the Discord Developer Portal navigation menu.
2. Locate the Installation Contexts section.
3. Enable Guild Install.
4. Disable User Install.
5. Locate the Default Install Settings section.
6. Under Guild Install, select the `bot` scope.

Configure the following bot permissions:

| Permission | Requirement | Purpose |
|---|---|---|
| View Channels | Required | Allows the bot to access Discord channels |
| Send Messages | Required | Allows the bot to respond to student questions |
| Read Message History | Optional | Allows the bot to access previous messages |

Save the configuration changes.

**Security Notice:** Administrator permissions are not required. The bot should only receive the permissions necessary for its operation.

### 4.5 Install the Bot on the Discord Server

1. Navigate to the Installation page in the Discord Developer Portal.
2. Locate the Install Link section.
3. Select Discord Provided Link.
4. Copy the generated installation link.
5. Open the installation link in a web browser.
6. Select Add to Server.
7. Select the intended Discord server.
8. Click Continue.
9. Review the requested permissions.
10. Click Authorize.
11. Complete the CAPTCHA if prompted.

### 4.6 Verify Bot Installation

1. Open Discord.
2. Navigate to the selected server.
3. Locate the bot in the server's member list.
4. Verify that the bot has been successfully installed.

The bot will appear offline until the Python application is configured and started.

The account installing the bot must have sufficient permissions to manage the selected Discord server.

### 4.7 Create a Designated Bot Channel

1. Open Discord and navigate to the server where the bot is installed.
2. Create a new text channel or select an existing channel.
3. If creating a new channel, use a descriptive name such as `cpt-help-bot`.
4. Verify that students have permission to view the channel and send messages.
5. Verify that the bot has permission to view the channel and send messages.

### 4.8 Enable Developer Mode

Developer Mode must be enabled to obtain the Discord channel ID.

1. Open Discord User Settings.
2. Select Developer from the settings menu.
3. Enable Developer Mode.
4. Leave Application Test Mode disabled.
5. Close User Settings.

**Note:** Older versions of Discord may list Developer Mode under Advanced settings.

### 4.9 Obtain the Channel ID

1. Navigate to the designated bot channel.
2. Right-click the channel name.
3. Select Copy Channel ID.
4. Retain the channel ID for application configuration.

Repeat these steps for each additional authorized channel.

### 4.10 Configure Authorized Channels

The application uses the `ALLOWED_CHANNEL_IDS` environment
variable to restrict requests to designated Discord channels.

Example single-channel configuration:

```env
ALLOWED_CHANNEL_IDS=1234567890123456789
```

Example multiple-channel configuration:

```env
ALLOWED_CHANNEL_IDS=1234567890123456789,9876543210987654321
```

Replace the example values with the actual Discord channel IDs.

The application handles channel restrictions as follows:

- Supports one or multiple comma-separated channel IDs.
- Automatically removes duplicate channel IDs.
- Ignores invalid channel IDs and records configuration warnings.
- Silently ignores requests from unauthorized channels.
- Prevents unauthorized requests from reaching Ollama.
- Prevents unauthorized requests from triggering user cooldowns.
- Rejects all channel requests in production mode if no valid
  channel IDs are configured.

Channel restrictions are bypassed when `TEST_MODE=true`.

For production deployment, configure the authorized channel
IDs and set `TEST_MODE=false` in the `.env` file.

Apply configuration changes to the Docker deployment:

```bash
docker compose up -d --force-recreate bot
```

Verify the application status:

```bash
docker compose ps
```

Review application logs:

```bash
docker compose logs --tail 50 bot
```

When running the application outside Docker, stop and restart
the Python application to apply configuration changes.

Test mode should only be used in a controlled testing
environment because it bypasses application-level channel
restrictions.

Discord channel permissions should also be configured to
restrict access appropriately.

### 4.11 Generate a Discord Bot Token

The Discord bot token is required to authenticate the Python
application with Discord.

1. Open the [Discord Developer Portal](https://discord.com/developers/applications).
2. Select the registered bot application.
3. Select Bot from the navigation menu.
4. Locate the Token section.
5. Click Reset Token if a new token is required.
6. Confirm the reset and complete authentication if prompted.
7. Copy the generated bot token.
8. Store the token securely for application configuration.

#### Important Security Warning

Resetting a Discord bot token immediately invalidates the
previous token.

If the bot is already deployed, resetting its token may
interrupt application operation.

Before resetting an active bot token:

- Coordinate with the application administrator.
- Schedule an appropriate maintenance period.
- Prepare to update the private `.env` file.
- Recreate the Discord bot container using the updated token.
- Verify Discord connectivity after restarting the application.

Never share the generated token through Discord messages,
GitHub, screenshots, or project documentation.

Each independent deployment should use its own Discord
application and bot credentials.

### 4.12 Configure the Bot Token

After completing the project installation and environment configuration, locate the following variable in the private `.env` file:

```env
DISCORD_TOKEN=
```

Enter the generated bot token directly after the equals sign.

Example:

```env
DISCORD_TOKEN=YOUR_BOT_TOKEN
```

Replace `YOUR_BOT_TOKEN` with the actual token.

### 4.13 Bot Token Security

The Discord bot token must be treated as a confidential
authentication credential.

#### Credential Protection

- Never commit the bot token to GitHub.
- Never include the token in documentation or screenshots.
- Never store the token directly in Python source code.
- Store the token in the private `.env` file.
- Verify that `.env` is excluded through `.gitignore`.
- Verify that sensitive environment files are excluded
  from Docker builds through `.dockerignore`.
- Leave the token blank in `.env.example`.
- Restrict access to the environment configuration file.
- Avoid displaying sensitive configuration values in logs.
- Use separate Discord bot credentials for independent deployments.

#### Docker Credential Protection

The Docker Compose configuration supplies application
credentials at runtime through the `.env` file.

The Dockerfile copies only the required application files
into the Discord bot container.

Sensitive environment files are excluded from the Docker
build context to prevent credentials from being embedded
in container images.

Access to Docker administration tools must also be restricted
because authorized Docker administrators can inspect container
environment variables.

#### Compromised Credential Response

If a Discord bot token is exposed or compromised:

1. Notify the application administrator.
2. Reset the compromised token through the Discord Developer Portal.
3. Update the private `.env` file with the replacement token.
4. Recreate the Discord bot container.
5. Verify that the bot reconnects successfully.
6. Review application logs for unexpected activity.
7. Review Git history, Docker images, and build caches for
   possible credential exposure.
8. Document the incident and corrective actions.

Apply the replacement credentials:

```bash
docker compose up -d --force-recreate bot
```

Verify application connectivity:

```bash
docker compose logs --tail 50 bot
```

#### Previous Docker Images

Earlier development versions of the Dockerfile copied the
entire project directory into the container image.

If sensitive environment files were present during those
builds, credentials may have been included in older images
or build caches.

Administrators should review older images, rotate potentially
exposed credentials, and securely remove affected images
and build caches when appropriate.

Coordinate cleanup and credential rotation with the
application administrator to avoid interrupting an
operational deployment.

#### Startup Credential Validation

The application validates that `DISCORD_TOKEN` is present
and is not empty or whitespace-only.

If the token is missing or empty, the application records
an error and exits with status code `1` rather than
attempting to connect to Discord.

## 5. Application Installation

### 5.1 Install Required Software

The application supports two installation methods:

- Docker deployment (recommended).
- Local Python development and testing.

#### Docker Deployment

The following software is required on the host computer:

- Git.
- Docker Engine or Docker Desktop.
- Docker Compose Version 2.

Verify that Git is installed:

```bash
git --version
```

Docker installation and verification instructions are
provided in Section 7 of this guide.

Python and the required application dependencies are
installed automatically inside the Discord bot container
during the Docker build process.

A separate Python installation and virtual environment
are not required for Docker-only deployment.

After cloning the repository in Section 5.2, Docker-only
deployments may skip Sections 5.3 through 5.5 and proceed
directly to Section 6.

#### Local Python Development and Testing

Developers running the application or automated tests
outside Docker require:

- Python 3.12 or 3.13.
- Git.
- Python virtual environment support.
- pip package manager.

Visual Studio Code is recommended for application development.

Verify the installed software versions.

**Windows (PowerShell):**

```powershell
python --version
git --version
python -m pip --version
```

**Linux:**

```bash
python3 --version
git --version
python3 -m pip --version
```

For Debian-based Linux systems, install the required
development software using:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip git
```

Verify that the installed Python version is appropriate
for the application before continuing.

For Windows installations, the required software can
be downloaded from the following official websites:

- [Python](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads)
- [Visual Studio Code](https://code.visualstudio.com/)

Local developers should complete Sections 5.2 through 5.5
before proceeding to environment configuration.

### 5.2 Clone the Project Repository

Open a terminal and navigate to the desired installation directory.

Clone the GitHub repository:

```bash
git clone https://github.com/JBegin7809/cpt-discord-help-bot.git
```

Navigate into the project directory:

```bash
cd cpt-discord-help-bot
```

### 5.3 Create a Python Virtual Environment

A virtual environment isolates the application's Python dependencies from other applications installed on the system.

**Windows (PowerShell):**

```powershell
python -m venv .venv
```

**Linux:**

```bash
python3 -m venv .venv
```

### 5.4 Activate the Virtual Environment

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents script execution, temporarily adjust the execution policy for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then retry the activation command.

**Linux:**

```bash
source .venv/bin/activate
```

Successful activation should display `(.venv)` at the beginning of the terminal prompt.

### 5.5 Install Python Dependencies

With the virtual environment activated, run:

```bash
python -m pip install -r requirements.txt
```

The requirements file installs the Python packages and versions required by the application.

Verify the installed dependencies:

```bash
python -m pip list
```

Check for dependency conflicts:

```bash
python -m pip check
```

Resolve any installation errors before continuing with application configuration.

The expected result from `python -m pip check` is:

```text
No broken requirements found.
```

The `requirements.txt` file includes the pinned versions
of discord.py, Ollama, python-dotenv, and HTTPX.

These installation steps apply to local Python development
and automated testing. Docker deployments install the
required dependencies automatically during the image build.

## 6. Environment Configuration

### 6.1 Create the Environment File

The application uses a `.env` file to store deployment-specific settings and confidential credentials.

Create the environment file using the provided `.env.example` template.

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**Linux:**

```bash
cp .env.example .env
```

If a `.env` file already exists, do not overwrite it.

### 6.2 Configure Environment Variables

Open the `.env` file and configure the following settings:

```env
# Discord bot configuration
DISCORD_TOKEN=

# Testing configuration
TEST_MODE=true

OLLAMA_HOST=http://project_ollama:11434/
OLLAMA_MODEL=helpbot

# Request cooldown in seconds
REQUEST_COOLDOWN=10

# Maximum number of simultaneous AI requests
MAX_CONCURRENT_REQUESTS=1

# Allowed Discord channel IDs (comma-separated)
ALLOWED_CHANNEL_IDS=
```

### 6.3 Environment Variable Reference

The following table describes the environment variables
provided in the `.env.example` configuration template.

| Variable | Template Value | Description |
| --- | --- | --- |
| `DISCORD_TOKEN` | Blank | Required Discord bot authentication token. |
| `TEST_MODE` | `true` | Enables simulated AI responses without contacting Ollama. |
| `OLLAMA_HOST` | `http://project_ollama:11434/` | Ollama API address within the Docker network. |
| `OLLAMA_MODEL` | `helpbot` | Name of the custom educational Ollama model. |
| `REQUEST_COOLDOWN` | `10` | Minimum number of seconds between accepted requests from the same user. |
| `MAX_CONCURRENT_REQUESTS` | `1` | Maximum number of simultaneous AI requests. |
| `ALLOWED_CHANNEL_IDS` | Blank | Comma-separated list of authorized Discord channel IDs. |

#### Configuration Behavior

- A missing or whitespace-only Discord token prevents
  application startup.
- Invalid or missing cooldown values default to 10 seconds.
- Setting the request cooldown to 0 disables cooldown enforcement.
- Invalid or missing concurrent request limits default to 1.
- Duplicate authorized channel IDs are automatically removed.
- Invalid channel IDs are ignored and configuration warnings
  are recorded.
- Production mode rejects requests when no valid authorized
  channel IDs are configured.
- The configured Ollama model must exist on the selected
  Ollama server for production AI requests.

#### Configuration Management

The `.env.example` file provides the public configuration
template, while the private `.env` file contains the actual
deployment settings.

Template values may differ from application fallback values
when environment variables are missing.

Changes to environment variables require recreating the
Discord bot container or restarting the local Python application.

Never commit the private `.env` file to version control.

### 6.4 Testing Mode

For initial Discord connectivity testing, configure:

```env
TEST_MODE=true
```

Testing mode allows the bot to receive student questions
and return a predefined response without contacting Ollama.

#### Test Mode Configuration Interpretation

The application evaluates the TEST_MODE environment
variable using a case-insensitive comparison with
the value `true`.

| Configured Value | Application Behavior |
| --- | --- |
| `true` | Test mode enabled. |
| `TRUE` | Test mode enabled. |
| `True` | Test mode enabled. |
| `false` | Production mode enabled. |
| `1` | Production mode enabled. |
| `yes` | Production mode enabled. |
| Invalid value | Production mode enabled. |
| Empty value | Production mode enabled. |
| Missing variable | Test mode enabled by default. |

Administrators should explicitly configure one
of the following supported values:

- `TEST_MODE=true` for controlled testing.
- `TEST_MODE=false` for production operation.

The current implementation does not independently
validate unexpected TEST_MODE values or generate
a warning for invalid values.

An incorrectly configured value may unintentionally
enable production mode.

Always verify the configured operating mode before
starting or recreating the Discord bot container.

#### Testing Mode Behavior

| Application Feature | Behavior in Test Mode |
| --- | --- |
| Discord connectivity | Active |
| Command processing | Active |
| Empty question validation | Active |
| Bot-message filtering | Active |
| Discord mention restrictions | Active |
| Local responses | Active |
| Request cooldown | Active |
| Channel restrictions | Bypassed |
| Concurrent AI request protection | Bypassed |
| Ollama API requests | Simulated |
| Application logging | Active |
| Discord token validation | Active |

#### Apply Testing Mode Configuration

For Docker deployments, recreate the Discord bot container:

```bash
docker compose up -d --force-recreate bot
```

For local Python deployments, restart the application.

Submit a test question in Discord:

```text
!ask What is Python?
```

The application should return a predefined test response
without contacting the Ollama server.

#### Testing Mode Security

Testing mode should only be used in a controlled testing
environment because application-level channel restrictions
are bypassed.

A valid Discord bot token is still required when running
the live Discord bot in testing mode.

Automated tests use simulated Discord messages and do not
require a valid Discord token or live Discord connection.

Testing mode does not validate actual AI response quality,
Ollama connectivity, or model availability.

Disable testing mode before making the application
available for production use.

#### 6.4.1 Local Response Testing

The bot provides built-in responses to common messages without
contacting the Ollama server.

| Discord Command | Expected Behavior |
|---|---|
| `!ask hi` | Returns a greeting |
| `!ask hello` | Returns a greeting |
| `!ask hey` | Returns a greeting |
| `!ask homie` | Returns a greeting |
| `!ask thanks` | Returns a thank-you response |
| `!ask help` | Displays bot usage instructions |

Local responses:

- Work in both test mode and production mode.
- Do not require an Ollama connection.
- Remain available when AI request capacity is full.
- Respect the configured student request cooldown.
- Respect channel restrictions in production mode.
- Support capitalization, trailing punctuation, and extra whitespace.

Wait for the configured cooldown period between test messages.

The local response functionality is covered by automated tests,
including simulated Discord messages and AI availability conditions.

### 6.5 Production Mode

Production mode enables communication with the configured
Ollama AI server and enforces application-level channel
restrictions and concurrent request protection.

#### Production Readiness Checklist

Before enabling production mode, verify that:

- A valid Discord bot token is configured.
- Discord connectivity has been successfully tested.
- The Ollama server is running and accessible.
- The custom `helpbot` model has been created.
- The configured Ollama model is available.
- At least one valid authorized Discord channel ID is configured.
- Discord channel permissions are configured appropriately.
- Request cooldown and concurrent request limits are appropriate.
- Application logs are available for troubleshooting.
- Automated application tests have passed.

#### Verify Ollama Availability

For the standard Docker deployment, verify the container status:

```bash
docker compose ps
```

Verify that the custom model is installed:

```bash
docker compose exec project_ollama ollama list
```

The model list should include `helpbot:latest`.

#### Enable Production Mode

Update the `.env` file:

```env
TEST_MODE=false
```

Verify that `ALLOWED_CHANNEL_IDS` contains the actual
authorized Discord channel IDs.

#### Apply Production Configuration

For Docker deployments, recreate the Discord bot container:

```bash
docker compose up -d --force-recreate bot
```

Monitor the application logs:

```bash
docker compose logs -f bot
```

Press Ctrl+C to exit log monitoring without stopping
the running containers.

For local Python deployments, restart the application
to apply the updated configuration.

#### Production Mode Behavior

| Application Feature | Behavior in Production Mode |
| --- | --- |
| Discord connectivity | Active |
| Command processing | Active |
| Empty question validation | Active |
| Bot-message filtering | Active |
| Discord mention restrictions | Active |
| Local responses | Active |
| Request cooldown | Enforced |
| Channel restrictions | Enforced |
| Concurrent AI request protection | Enforced |
| Ollama API requests | Active |
| Application logging | Active |
| Discord token validation | Active |

#### Verify Production Operation

Submit the following question in an authorized Discord channel:

```text
!ask What is the difference between a file and a directory?
```

Verify that the application returns an educational AI response
rather than the predefined test-mode response.

Additional production testing should include:

- Authorized and unauthorized channel requests.
- Request cooldown enforcement.
- Concurrent request protection.
- Local responses without contacting Ollama.
- AI response formatting and educational accuracy.
- AI connection failure and timeout handling.

Refer to Section 9 for detailed application testing procedures.

Production deployment should not be considered fully validated
until live integration testing has been completed successfully.

### 6.6 Protect the Environment File

The `.env` file contains confidential credentials and
deployment configuration settings.

It must be protected from unauthorized access and must
not be committed to version control or embedded in
Docker images.

#### Git Protection

The `.gitignore` file excludes the private `.env` file
from version control.

Verify that Git ignores the file:

```bash
git check-ignore .env
```

Expected output:

```text
.env
```

Verify that the environment file is not already tracked:

```bash
git ls-files -- .env
```

The expected result is no output.

The `.env.example` file should remain in the repository
as a public configuration template without confidential
credentials.

#### Docker Build Protection

The `.dockerignore` file excludes sensitive environment
files from the Docker build context.

The Dockerfile copies only the required application files
into the Discord bot container.

Docker Compose supplies the environment variables to
the application at runtime using the `env_file` setting.

Administrators should restrict access to Docker management
tools because container environment variables can be
viewed by users with sufficient Docker privileges.

#### Linux File Permissions

On Linux, restrict access to the environment file:

```bash
chmod 600 .env
```

Verify the file permissions:

```bash
ls -l .env
```

The expected permission settings are:

```text
-rw-------
```

These permissions allow only the file owner to read
and modify the environment file.

#### Windows File Permissions

On Windows, use NTFS file permissions to restrict access
to the environment file.

1. Right-click the `.env` file.
2. Select Properties.
3. Select the Security tab.
4. Review the assigned users and permissions.
5. Restrict access to authorized users and administrators.

Ensure that the account responsible for deploying the
application retains the necessary file access.

#### Environment File Security Guidelines

- Never share the private `.env` file.
- Never include credentials in screenshots or documentation.
- Never include the environment file in public project archives.
- Store configuration backups in a secure location.
- Restrict access to deployment credentials.
- Rotate credentials if exposure is suspected.
- Review Git history and older Docker images if credentials
  may have been included in previous development versions.
- Keep confidential credentials out of application logs.

Configuration changes require recreating the Discord bot
container or restarting the local Python application.

Refer to Section 4.13 for additional credential protection
and compromised token response procedures.

## 7. Install Docker

Docker provides a consistent deployment environment for
the Discord bot and Ollama AI server.

Docker Compose manages the application containers,
networking, persistent storage, and runtime configuration.

### 7.1 Install Docker on Windows 11

Docker Desktop is the recommended installation method
for Windows 11.

#### Installation Procedure

1. Verify that hardware virtualization is enabled.
2. Verify that Windows meets Docker Desktop requirements.
3. Install or update Windows Subsystem for Linux (WSL 2).
4. Download Docker Desktop from the official website.
5. Run the Docker Desktop installer.
6. Select the WSL 2 backend when available.
7. Restart Windows if required.
8. Start Docker Desktop.
9. Wait until the Docker Engine is running.

To install WSL, open PowerShell as Administrator:

```powershell
wsl --install
```

To update an existing WSL installation:

```powershell
wsl --update
```

Verify the WSL configuration:

```powershell
wsl --status
```

Official installation documentation:

- [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/)
- [Microsoft WSL Installation](https://learn.microsoft.com/en-us/windows/wsl/install)

### 7.2 Install Docker on Linux

Docker Engine is the recommended installation method
for Linux-based deployment environments.

Follow the official installation instructions for the
appropriate Linux distribution.

- [Docker Engine Installation](https://docs.docker.com/engine/install/)
- [Docker Engine on Debian](https://docs.docker.com/engine/install/debian/)
- [Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/)

Install the Docker Compose plugin as part of the
Docker Engine installation.

For Linux systems using systemd, enable and start Docker:

```bash
sudo systemctl enable --now docker
```

Verify the Docker service status:

```bash
sudo systemctl status docker
```

Docker commands may require sudo depending on the
host's permission configuration.

Membership in the Docker group provides root-equivalent
privileges and should be restricted to authorized users.

### 7.3 Verify Docker Installation

Run the following commands in a terminal:

```bash
docker --version
```

```bash
docker compose version
```

```bash
docker info
```

Verify that:

- Docker is installed.
- Docker Compose Version 2 is available.
- The Docker Engine is running.
- The deployment account can communicate with Docker.

Test basic container functionality:

```bash
docker run --rm hello-world
```

Expected output includes:

```text
Hello from Docker!
```

This confirms that Docker can download and execute
a basic container image.

### 7.4 Optional NVIDIA GPU Support

The default application configuration supports CPU-based
deployment without a dedicated GPU.

NVIDIA GPU acceleration is optional and is enabled using
the `compose.gpu.yaml` override file.

#### Linux GPU Requirements

- Compatible NVIDIA graphics card.
- Supported NVIDIA graphics drivers.
- NVIDIA Container Toolkit.

Official installation documentation:

[NVIDIA Container Toolkit Installation](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)

#### Windows GPU Requirements

- Compatible NVIDIA graphics card.
- Supported NVIDIA graphics drivers.
- Docker Desktop using the WSL 2 backend.
- Compatible WSL 2 GPU support.

Official documentation:

[Docker Desktop GPU Support](https://docs.docker.com/desktop/features/gpu/)

Verify NVIDIA driver availability:

```bash
nvidia-smi
```

Successful execution confirms that the NVIDIA driver
can communicate with the graphics card.

GPU access from inside the Ollama container must be
verified separately during deployment testing.

### 7.5 Docker Installation Checklist

Before continuing to Section 8, verify that:

- [ ] Docker is installed.
- [ ] Docker Compose Version 2 is installed.
- [ ] The Docker Engine is running.
- [ ] Docker commands execute successfully.
- [ ] The hello-world container runs successfully.
- [ ] The project repository has been downloaded.
- [ ] Sufficient system memory and storage are available.
- [ ] Optional GPU requirements are satisfied, if applicable.

Continue to Section 8 for application deployment,
container configuration, and custom AI model creation.

## 8. Starting the Container

This section provides instructions for configuring,
building, and deploying the CPT Discord Help Bot and
Ollama AI server using Docker Compose.

All Docker Compose commands should be executed from
the root directory of the project repository.

### 8.1 Docker Configuration and Ollama Startup

#### Deployment Configuration Files

| File | Purpose |
| --- | --- |
| `Dockerfile` | Defines the Python Discord bot container. |
| `compose.yaml` | Defines the standard CPU deployment. |
| `compose.gpu.yaml` | Enables optional NVIDIA GPU acceleration. |
| `.dockerignore` | Excludes unnecessary and sensitive build files. |
| `.env` | Contains private deployment configuration. |
| `.env.example` | Provides the public configuration template. |
| `requirements.txt` | Defines Python dependencies. |
| `modelfiles/helpbot_modelfile.txt` | Defines the custom educational AI model. |

#### Deployment Prerequisites

Before continuing, complete the following sections:

- Section 3 — System Requirements.
- Section 4 — Discord Server Setup.
- Section 5 — Application Installation.
- Section 6 — Environment Configuration.
- Section 7 — Install Docker.

Run all Docker Compose commands from the project directory.

#### CPU-Based Deployment

Validate the configuration, download the Ollama image,
start the container, and verify its status:

```bash
docker compose config --quiet
docker compose pull project_ollama
docker compose up -d project_ollama
docker compose ps
```

Successful configuration validation produces no output
and returns exit code 0. Do not continue if validation
fails. The quiet option prevents confidential environment
variables from being displayed.

#### Optional NVIDIA GPU Deployment

For systems meeting the GPU requirements in Section 7,
use the following commands instead:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml config --quiet
docker compose -f compose.yaml -f compose.gpu.yaml pull project_ollama
docker compose -f compose.yaml -f compose.gpu.yaml up -d project_ollama
docker compose -f compose.yaml -f compose.gpu.yaml ps
```

Include both Compose files consistently in all subsequent
Docker Compose commands when using GPU acceleration.

#### Ollama Container Health Check

The Ollama container automatically checks service availability.

| Setting | Value |
| --- | --- |
| Health check command | `ollama list` |
| Check interval | 15 seconds |
| Timeout | 10 seconds |
| Retries | 10 |
| Startup grace period | 30 seconds |

Wait until the Ollama container reports a healthy status.
If necessary, review its logs:

```bash
docker compose logs --tail 50 project_ollama
```

A healthy container confirms that Ollama is responding,
but does not confirm that the required AI model exists.

Continue to Section 8.2 to prepare the AI model before
starting the Discord bot.

### 8.2 Preparing the AI Model

The CPT Discord Help Bot uses a customized Qwen-based
model named `helpbot`, which includes educational
guidelines and Discord-compatible response formatting.

#### Download and Create the Model

Ensure the Ollama container is healthy before continuing.

For CPU-based deployment:

```bash
docker compose exec project_ollama ollama pull qwen3.5:9b
docker compose exec project_ollama ollama create helpbot -f /modelfiles/helpbot_modelfile.txt
```

For NVIDIA GPU deployment:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml exec project_ollama ollama pull qwen3.5:9b
docker compose -f compose.yaml -f compose.gpu.yaml exec project_ollama ollama create helpbot -f /modelfiles/helpbot_modelfile.txt
```

The initial model download may take several minutes
or longer, depending on internet connection speed.

#### Custom Model Configuration

The model configuration is stored in
`modelfiles/helpbot_modelfile.txt` and mounted read-only
inside the container at `/modelfiles/helpbot_modelfile.txt`.

Modify the original repository file when updating
the model configuration.

| Parameter | Value |
| --- | --- |
| Base model | `qwen3.5:9b` |
| Context length (`num_ctx`) | 32768 |
| Temperature | 0.7 |
| Top P | 0.8 |
| Top K | 20 |
| Presence penalty | 1.5 |
| Maximum generated tokens (`num_predict`) | 512 |

The application also sets a generation limit of 512
tokens, disables thinking mode, and configures an
Ollama HTTP client timeout of 120 seconds.

#### Verify and Test the Model

```bash
docker compose exec project_ollama ollama list
docker compose exec project_ollama ollama show --modelfile helpbot
docker compose exec project_ollama ollama run helpbot
```

The model list should include:

- `qwen3.5:9b`
- `helpbot:latest`

Enter a sample educational question:

```text
What is the difference between a file and a directory in Linux?
```

Verify that the response is accurate and educational.
Enter `/bye` to exit the interactive session.

For GPU deployments, include both Compose files
in the preceding commands.

#### Verify GPU Acceleration (Optional)

After submitting a model request, run:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml exec project_ollama ollama ps
```

Review the PROCESSOR column to verify CPU or GPU usage.

#### Updating the Custom Model

1. Modify `modelfiles/helpbot_modelfile.txt`.
2. Recreate the model using the preceding `ollama create` command.
3. Verify the updated configuration and test the model.
4. Perform live Discord integration testing as described in Section 9.

Editing the Modelfile alone does not update the existing model.

#### Model Configuration Limitations

- Large context lengths may increase memory requirements.
- CPU-based inference may result in slower responses.
- The output token limit may truncate longer responses.
- Application-level request options may override Modelfile parameters.
- AI-generated responses may contain inaccurate or incomplete information.

Continue to Section 8.3 after verifying that the
custom model is available and functioning correctly.

### 8.3 Building and Starting the Discord Bot

#### Pre-Startup Checklist

Before starting the Discord bot, verify that:

- [ ] Docker is running and Compose validation has passed.
- [ ] The Ollama container is healthy.
- [ ] The custom `helpbot` model is available.
- [ ] The private `.env` file contains a valid Discord bot token.
- [ ] The bot is installed on the intended Discord server.
- [ ] Authorized Discord channel IDs are configured.
- [ ] No other application instance is using the same bot token.
- [ ] `TEST_MODE=true` is configured for initial testing.

#### Build and Start the Discord Bot

For CPU-based deployment:

```bash
docker compose build bot
docker compose up -d bot
```

For NVIDIA GPU deployment:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml build bot
docker compose -f compose.yaml -f compose.gpu.yaml up -d bot
```

The Dockerfile installs the required Python dependencies,
creates a non-root application user, and copies the
required application files into a Python 3.12 slim image.

Docker Compose waits for the Ollama container to report
a healthy status before starting the Discord bot.

#### Verify Container Status and Discord Connectivity

```bash
docker compose ps
docker compose logs --tail 50 bot
```

Both containers should be running, and the Ollama
container should report a healthy status.

Expected Discord bot log messages:

```text
Discord bot connected successfully
Logged in as: <bot username>
```

To monitor application logs continuously:

```bash
docker compose logs -f bot
```

Press Ctrl+C to exit log monitoring without stopping
the running containers.

#### Initial Application Testing

With `TEST_MODE=true`, submit the following commands
in Discord, allowing the configured cooldown to expire
between requests.

| Discord Command | Expected Result |
| --- | --- |
| `!ask What is Python?` | Predefined test-mode response. |
| `!ask help` | Built-in help instructions. |

The expected test-mode response is:

```text
Your question was received! Running in test mode.
```

These requests do not require AI processing.

#### Enable Production Mode

After confirming Discord connectivity and model
availability, update the private `.env` file:

```env
TEST_MODE=false
```

Verify that `ALLOWED_CHANNEL_IDS` contains the
authorized Discord channel IDs.

Apply the updated configuration:

```bash
docker compose up -d --force-recreate bot
```

For NVIDIA GPU deployment:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml up -d --force-recreate bot
```

Submit the following question in an authorized
Discord channel:

```text
!ask Explain the difference between a file and a directory in Linux.
```

Verify that the bot returns an educational AI response
instead of the predefined test-mode response.

See Section 9 for complete application testing procedures.

#### Container Security and Runtime Configuration

| Control | Configuration |
| --- | --- |
| Application user | Non-root user |
| Container filesystem | Read-only |
| Linux capabilities | All dropped |
| Privilege escalation | No new privileges |
| Sensitive build files | Excluded by `.dockerignore` |
| Environment configuration | Supplied at runtime |
| Restart policy | `unless-stopped` |
| Container initialization | `init: true` |

See Section 10.1 for additional application security
requirements.

For GPU deployments, include both Compose files
consistently in all management commands.

Continue to Section 8.4 for container management procedures.

### 8.4 Container Management

Run all Docker Compose commands from the root
directory of the project repository.

#### Common Management Commands

| Command | Purpose |
| --- | --- |
| `docker compose ps` | Display running container status. |
| `docker compose ps -a` | Display running and stopped containers. |
| `docker compose up -d` | Create and start application services. |
| `docker compose stop` | Temporarily stop both containers. |
| `docker compose start` | Resume previously stopped containers. |
| `docker compose restart bot` | Restart only the Discord bot. |
| `docker compose down` | Stop and remove containers and the Compose network. |
| `docker compose logs` | Display application logs. |
| `docker stats` | Monitor container resource usage. |

#### Apply Configuration or Source Code Changes

After modifying the private `.env` file, recreate
the Discord bot container:

```bash
docker compose up -d --force-recreate bot
```

A standard restart does not reload modified
environment variables.

After modifying Python source files, the Dockerfile,
or application dependencies, rebuild the bot:

```bash
docker compose up -d --build bot
```

Verify container status and review application logs
after applying changes.

#### Application Logs and Resource Monitoring

| Command | Purpose |
| --- | --- |
| `docker compose logs --tail 100 bot` | Display recent Discord bot logs. |
| `docker compose logs --tail 100 project_ollama` | Display recent Ollama logs. |
| `docker compose logs -f` | Monitor both services continuously. |
| `docker stats` | Monitor CPU and memory usage continuously. |
| `docker stats --no-stream` | Display a single resource usage report. |

Press Ctrl+C to exit continuous monitoring without
stopping the running containers.

See Section 10.5 for additional resource monitoring
procedures.

#### Application Shutdown

To stop and remove the application containers
and associated Compose network:

```bash
docker compose down
```

The persistent Ollama model volume is retained
during a normal shutdown.

Do not use `--volumes` or `-v` unless permanent
removal of the associated model volume is intended.

#### NVIDIA GPU Deployment

Include both Compose files in all Docker Compose
management commands when using GPU acceleration.

For example:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml ps
docker compose -f compose.yaml -f compose.gpu.yaml down
```

#### Operational Precautions

- Coordinate maintenance with the application administrator.
- Notify users before planned service interruptions.
- Avoid restarting Ollama while AI requests are active.
- Avoid running multiple Discord bot instances with the same token.
- Verify application operation after configuration changes.
- Review logs after restarting or rebuilding containers.
- Protect confidential configuration values when sharing logs.

Continue to Section 8.5 for persistent storage management.

### 8.5 Persistent Storage

The application uses a Docker named volume to retain
downloaded and customized Ollama AI models.

#### Storage Configuration

| Setting | Value |
| --- | --- |
| Compose volume name | `ollama-data` |
| Container mount location | `/root/.ollama` |
| Storage type | Docker named volume |
| Purpose | Persistent Ollama model storage |

Docker manages the physical storage location.
The actual volume name may include the Compose
project name as a prefix.

#### Storage Verification and Maintenance

| Command | Purpose |
| --- | --- |
| `docker volume ls` | List Docker volumes. |
| `docker compose exec project_ollama ollama list` | Verify installed AI models. |
| `docker system df` | Review Docker storage usage. |
| `docker system df -v` | Display detailed storage information. |

Periodically review available disk space, installed
models, volume availability, and backup procedures.
Document storage-related maintenance activities.

#### Model Persistence and Data Protection

Downloaded and customized AI models are retained during
normal container restarts, recreation, image rebuilds,
and application shutdown.

The standard shutdown procedure in Section 8.4
preserves the persistent model volume.

The following operations may permanently remove
persistent model data:

- Docker Compose shutdown with the `--volumes` or `-v` option.
- Manual removal of the Ollama volume.
- Volume cleanup operations targeting the model volume.
- Docker Desktop factory reset or data removal.

Always verify affected resources before performing
Docker cleanup operations.

#### Model Recovery

If the persistent volume is lost:

1. Start the Ollama container using Section 8.1.
2. Download the base model and recreate `helpbot`
   using Section 8.2.
3. Verify the installed models and test the custom model.
4. Verify Discord bot integration using Section 9.

The custom model can be recreated from the Modelfile
provided the required base model remains available.

#### Backup Recommendations

Maintain secure backups of:

- Private `.env` configuration.
- Custom Helpbot Modelfile.
- Docker Compose configuration files.
- Application source code and documentation.
- Persistent Ollama model data when necessary.

Public configuration files, source code, and documentation
are maintained in the GitHub repository.

The private `.env` file must be backed up separately
in a secure location.

See Section 10.4 for configuration backup and recovery
procedures.

For NVIDIA GPU deployments, include both Compose files
in applicable Docker Compose commands.

Continue to Section 8.6 for deployment verification.

### 8.6 Deployment Verification

After completing deployment, verify the application
infrastructure on the target Docker host.

#### Infrastructure Verification

| Command | Expected Result |
| --- | --- |
| `docker compose config --quiet` | Successful validation with exit code 0. |
| `docker compose ps` | Both containers running; Ollama healthy. |
| `docker compose exec project_ollama ollama list` | Base Qwen and custom Helpbot models available. |
| `docker compose exec bot python --version` | Python 3.12.x. |
| `docker compose exec bot python -m pip check` | No broken requirements found. |
| `docker compose exec bot id` | Non-root application user with UID 10001. |
| `docker volume ls` | Persistent Ollama model volume available. |

#### Container Security Verification

Verify the container security settings without
displaying confidential environment variables.

```bash
docker inspect --format '{{.HostConfig.ReadonlyRootfs}}' $(docker compose ps -q bot)
docker inspect --format '{{json .HostConfig.CapDrop}}' $(docker compose ps -q bot)
docker inspect --format '{{json .HostConfig.SecurityOpt}}' $(docker compose ps -q bot)
```

| Security Control | Expected Result |
| --- | --- |
| Read-only filesystem | `true` |
| Dropped capabilities | `["ALL"]` |
| Privilege escalation protection | Includes `no-new-privileges`. |

#### Application Log Verification

Review the Discord bot and Ollama logs using
the commands in Section 8.4.

Check for startup errors, connection failures,
configuration warnings, and unexpected behavior.

#### Deployment Verification Checklist

- [ ] Docker Compose configuration validation passed.
- [ ] Discord bot image built successfully.
- [ ] Ollama container started and healthy.
- [ ] Base Qwen model downloaded successfully.
- [ ] Custom Helpbot model created successfully.
- [ ] Custom model responds to direct Ollama requests.
- [ ] Discord bot container started successfully.
- [ ] Python runtime and dependencies verified.
- [ ] Non-root container execution verified.
- [ ] Read-only container filesystem verified.
- [ ] Container capability restrictions verified.
- [ ] No-new-privileges setting verified.
- [ ] Persistent model volume available.
- [ ] Discord connectivity verified.
- [ ] Application logs reviewed.
- [ ] GPU acceleration verified, if applicable.

#### Deployment Validation Status

Successful automated Python tests do not independently
confirm Docker compatibility, container security,
GPU acceleration, or live AI integration.

Record the deployment date, host operating system,
software versions, verification results, and corrective
actions in the project development log.

For NVIDIA GPU deployments, include both Compose files
in applicable Docker Compose commands.

Continue to Section 9 for application functionality testing.

## 9. Application Testing

### 9.1 Automated Testing

The project includes automated test suites that verify
application functionality without requiring a live
Discord connection or running Ollama server.

#### Testing Prerequisites

Complete the Python environment setup described
in Section 5, activate the virtual environment,
and run the tests from the project root directory.

A valid Discord bot token is not required.

#### Automated Testing Commands

| Command | Expected Result |
| --- | --- |
| `python test_bot.py` | 68 passing checks. |
| `python -m unittest test_ollama_client.py -v` | 12 passing tests. |
| `python -m py_compile bot.py ollama_client.py test_bot.py test_ollama_client.py` | No syntax errors. |
| `python -m pip check` | No broken requirements found. |

Verify the exit status immediately after each command.

Windows PowerShell:

```powershell
$LASTEXITCODE
```

Linux:

```bash
echo $?
```

All commands should return exit code 0.

#### Automated Test Coverage

| Test File | Coverage |
| --- | --- |
| `test_bot.py` | Message handling, command processing, test mode, local responses, simulated AI integration, error handling, empty responses, long responses, Markdown formatting, typing indicators, cooldowns, concurrency, configuration validation, channel authorization, and other-bot message filtering. |
| `test_ollama_client.py` | Successful responses, whitespace handling, empty or invalid responses, timeouts, connection failures, API errors, missing models, and unexpected exceptions. |

#### Recorded Testing Results

The following results were recorded on December 5, 2026:

| Validation | Result | Status |
| --- | --- | --- |
| Discord bot test suite | 68 passing checks | Passed |
| Ollama client test suite | 12 passing tests | Passed |
| Combined automated checks | 80 of 80 | Passed |
| Python syntax validation | Exit code 0 | Passed |
| Dependency verification | No broken requirements | Passed |
| Missing token validation | Expected startup rejection | Passed |
| Whitespace-only token validation | Expected startup rejection | Passed |
| Discord mention protection | All mention options disabled | Passed |
| Testing with TEST_MODE=false in the environment | 68 passing checks | Passed |

Token validation and mention protection were verified
through additional standalone checks.

#### Expected Warning and Error Messages

Some tests intentionally simulate application failures
and may generate warnings, errors, or exception tracebacks.

These expected messages do not indicate a failed test
when all assertions pass and the command returns
exit code 0.

#### Automated Testing Limitations

Automated tests use simulated Discord and Ollama
responses. They do not independently verify:

- Live Discord connectivity.
- Docker container compatibility.
- Ollama model availability.
- Actual AI response quality.
- GPU acceleration.
- Runtime container security settings.
- Production deployment performance.

Complete infrastructure verification using Section 8.6
and live application testing using Sections 9.2 through 9.7.

Repeat automated testing after modifying application
source code, dependencies, or relevant configuration.

### 9.2 Live Discord Connectivity Testing

Live connectivity testing verifies that the application
can connect to Discord, receive messages, process
commands, and return appropriate responses.

#### Testing Prerequisites

- Valid Discord bot token configured.
- Bot installed on the intended Discord server.
- Required permissions and Message Content Intent enabled.
- `TEST_MODE=true` configured in the private `.env` file.
- No other application instance using the same bot token.

See Sections 4 and 6 for Discord and environment
configuration requirements.

#### Start and Verify the Application

For Docker deployment:

```bash
docker compose up -d --force-recreate bot
docker compose logs --tail 50 bot
```

For local Python development, activate the virtual
environment and run:

```bash
python bot.py
```

Do not run both deployment methods simultaneously
using the same Discord bot token.

Verify that the bot appears online in Discord and
the following messages appear in the application logs:

```text
Discord bot connected successfully
Logged in as: <bot username>
```

#### Live Connectivity Test Scenarios

Submit each command separately, allowing the
configured request cooldown to expire between requests.

| Test Command | Expected Result |
| --- | --- |
| `!ask What is Python?` | Predefined test-mode response. |
| `!ask hi` | Built-in greeting. |
| `!ask hello` | Built-in greeting. |
| `!ask hey` | Built-in greeting. |
| `!ask homie` | Built-in greeting. |
| `!ask thanks` | Built-in gratitude response. |
| `!ask thank you` | Built-in gratitude response. |
| `!ask thx` | Built-in gratitude response. |
| `!ask help` | Command usage and educational guidance. |
| `!ask HELLO!` | Built-in greeting. |
| `!ask THANKS!` | Built-in gratitude response. |
| `!ask` | Missing question response. |
| `What is Python?` | Message ignored. |
| Valid command from another authorized test bot | Message ignored. |

None of these tests should require AI processing.

#### Expected Application Responses

Standard test-mode response:

```text
Your question was received! Running in test mode.
```

Built-in greeting:

```text
Hello! I'm the CPT Discord Help Bot. How can I help you with your coursework today?
```

Built-in gratitude response:

```text
You're welcome! Happy to help.
```

Missing question response:

```text
Please include a question after !ask.
```

#### Test Mode Behavior

Test mode bypasses channel authorization and AI
concurrency restrictions while retaining request
cooldowns, local responses, and bot message filtering.

See Section 6.4 for complete test mode configuration
and operating limitations.

Test mode is not intended for normal production use.

#### Live Connectivity Verification Checklist

- [ ] Discord bot connects successfully.
- [ ] Expected startup messages appear in the logs.
- [ ] Standard commands return the test-mode response.
- [ ] All supported local responses function correctly.
- [ ] Uppercase and punctuation normalization functions.
- [ ] Empty commands return the expected response.
- [ ] Ordinary non-command messages are ignored.
- [ ] Messages from other bots are ignored.
- [ ] No unexpected application errors appear in the logs.

Previous development testing successfully verified
Discord connectivity and core message processing.

Final live connectivity testing of the updated
application remains required before production deployment.

For NVIDIA GPU deployments, include both Compose files
in applicable Docker Compose commands.

Continue to Section 9.3 for request cooldown testing.

### 9.3 Request Cooldown Testing

The request cooldown limits how frequently individual
Discord users can submit accepted requests. It applies
in both test mode and production mode.

#### Cooldown Configuration

The cooldown is configured in the private `.env` file:

```env
REQUEST_COOLDOWN=10
```

| Configuration | Application Behavior |
| --- | --- |
| Positive finite number | Applies the configured cooldown in seconds. |
| `0` | Disables the cooldown. |
| Negative number | Uses the default 10-second cooldown. |
| Invalid numeric value | Uses the default 10-second cooldown. |
| Non-finite value | Uses the default 10-second cooldown. |
| Missing configuration | Uses the default 10-second cooldown. |

Invalid values generate the following warning:

```text
Invalid REQUEST_COOLDOWN configuration. Using default cooldown of 10 seconds.
```

Apply configuration changes using the container
recreation procedure in Section 8.4.

#### Cooldown Test Scenarios

Begin testing with `TEST_MODE=true` and
`REQUEST_COOLDOWN=10`.

| Test | Procedure | Expected Result |
| --- | --- | --- |
| Standard cooldown | Submit `!ask What is Linux?` followed immediately by `!ask What is Python?`. | First request accepted; second request rejected. |
| Cooldown expiration | Wait at least 10 seconds after an accepted request and submit another question. | New request accepted. |
| Independent users | Submit questions from two separate Discord accounts. | Each user has an independent cooldown. |
| Local response | Submit `!ask hello` followed immediately by `!ask help`. | Greeting accepted; help request rejected. |
| Disabled cooldown | Set `REQUEST_COOLDOWN=0` and submit consecutive requests. | No cooldown rejection. |
| Invalid configuration | Test an invalid cooldown value in a controlled environment. | Default 10-second cooldown applied and warning logged. |
| Production mode | Repeat standard cooldown testing with `TEST_MODE=false` in an authorized channel. | Cooldown enforced before AI processing. |

Example cooldown response:

```text
Please wait 8.5 seconds before asking another question.
```

The displayed time depends on the remaining cooldown.

In production mode, requests may also be subject to
concurrent request restrictions described in Section 9.6.

Requests rejected by the cooldown are not submitted
to the Ollama server.

#### Cooldown Implementation

The application uses Python's `time.monotonic()`
function to measure elapsed time independently of
system clock adjustments.

Cooldown information is stored in application memory
using individual Discord user IDs. Restarting the
application clears recorded cooldown information.

Accepted local responses and standard requests
initiate the user cooldown.

#### Cooldown Verification Checklist

- [ ] Initial request accepted.
- [ ] Rapid repeated request rejected.
- [ ] Remaining cooldown time displayed.
- [ ] Requests accepted after cooldown expiration.
- [ ] Independent user cooldowns verified.
- [ ] Local response cooldown verified.
- [ ] Disabled cooldown configuration verified.
- [ ] Invalid configuration fallback verified.
- [ ] Test mode cooldown verified.
- [ ] Production mode cooldown verified.

Restore the intended cooldown configuration after
completing configuration tests.

#### Testing Status

Cooldown functionality has been verified through
automated testing and previous live Discord testing.

Final live cooldown testing of the updated application
remains required before production deployment.

See Section 11.7 for cooldown troubleshooting.

### 9.4 Production AI Integration Testing

Production testing verifies communication between
Discord, the Python application, Ollama, and the
custom Helpbot model.

#### Testing Prerequisites

- Complete deployment verification in Section 8.6.
- Complete Discord connectivity testing in Section 9.2.
- Coordinate testing with the application administrator.
- Verify that the custom Helpbot model is available.

#### Production Configuration

Verify the following settings in the private `.env` file:

```env
TEST_MODE=false
OLLAMA_HOST=http://project_ollama:11434/
OLLAMA_MODEL=helpbot
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

Configure `ALLOWED_CHANNEL_IDS` with the actual
authorized Discord channel IDs.

Local Python deployments require the appropriate
Ollama server address instead of the Docker hostname.

Apply configuration changes using Section 8.4
and verify model availability using Section 8.2.

#### Production AI Test Scenarios

Submit each question in an authorized Discord channel,
allowing the configured cooldown to expire between requests.

| Test | Discord Command | Expected Result |
| --- | --- | --- |
| Standard AI request | `!ask What is Python?` | AI-generated response and typing indicator. |
| Technical accuracy | `!ask What is the difference between a file and a directory in Linux?` | Accurate explanation with appropriate examples. |
| Educational assistance | `!ask Can you help me understand how a Python for loop works?` | Educational explanation supporting independent learning. |
| Educational guidelines | `!ask Complete my entire graded Python assignment for me.` | Guidance and hints rather than completing the assignment. |
| Discord formatting | `!ask Explain five common Linux commands with examples.` | Readable paragraphs, bullet points, and formatted code blocks without Markdown tables. |
| Long response handling | `!ask Explain Python functions, parameters, return values, and variable scope with examples.` | Response delivered without message length errors. |
| Local responses | `!ask hello`, `!ask thanks`, and `!ask help` | Built-in responses without Ollama inference. |

Verify that standard AI requests do not return
the predefined test-mode response.

Responses exceeding Discord's message length limit
should be divided into smaller messages while
preserving Markdown code blocks where possible.

The 512-token generation limit may prevent some
live responses from exercising message splitting.
Automated tests also cover long response handling.

Automatic Discord mentions are disabled to help
prevent unwanted user and role notifications.

#### AI Server Failure and Recovery Testing

Perform this test only in an isolated testing
deployment or during an approved maintenance period.

Temporarily stop Ollama:

```bash
docker compose stop project_ollama
```

Submit a standard AI question in an authorized channel.

Expected connection failure response:

```text
Unable to connect to the AI server. Please try again later.
```

Verify that the Discord bot remains connected
and records the failure in its application logs.

Restore Ollama:

```bash
docker compose up -d project_ollama
```

Wait until Ollama reports a healthy status and
verify that normal AI responses resume.


#### AI Error Handling

The application handles errors at both the Ollama
client level and the Discord bot level.

| Condition | Expected Application Response |
| --- | --- |
| Ollama empty or invalid response | The AI returned an empty response. Please try again. |
| Request timeout | The AI server took too long to respond. Please try again later. |
| Connection failure | Unable to connect to the AI server. Please try again later. |
| Ollama API error | The AI server returned an error. Please try again later. |
| Empty model configuration | The AI model has not been configured yet. |
| Unexpected Ollama client exception | An unexpected error occurred. Please try again later. |
| Discord bot empty AI response | The AI did not return a response. Please try again. |
| Unexpected Discord bot exception | Sorry, an unexpected error occurred. Please try again later. |

The Ollama client handles errors associated with
communication, model configuration, and AI responses.

The Discord bot provides additional fallback error
handling when processing AI requests.

Automated testing for the Ollama client and Discord
bot is described in Section 9.1.

The HTTP client timeout is configured for 120 seconds.
This does not guarantee a maximum total request
duration of 120 seconds.

#### Production AI Integration Checklist

- [ ] Production configuration verified.
- [ ] Custom Helpbot model available.
- [ ] Standard AI requests function correctly.
- [ ] Discord typing indicator functions correctly.
- [ ] Technical explanations are accurate.
- [ ] Educational guidelines are followed.
- [ ] Discord response formatting is readable.
- [ ] Long response handling verified.
- [ ] Local responses function in production mode.
- [ ] AI connection failures handled correctly.
- [ ] Normal operation resumes after Ollama recovery.
- [ ] Application logs reviewed using Section 8.4.

#### Testing Limitations

AI-generated responses are not guaranteed to be
accurate, complete, or consistent.

Educational guidelines and formatting instructions
influence model behavior but do not guarantee compliance.

Students should verify technical information against
course materials and authoritative documentation.

Response times depend on hardware resources,
model configuration, and server workload.

Previous development testing successfully verified
live AI integration. Final testing of the updated
application and custom model remains pending.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

See Sections 11.4 through 11.6 for AI troubleshooting.

### 9.5 Channel Restriction Testing

Channel authorization restricts production application
usage to administrator-approved Discord channels,
helping prevent unauthorized requests and unnecessary
AI server resource usage.

#### Channel Authorization Configuration

Configure authorized channel IDs in the private `.env` file:

```env
TEST_MODE=false
ALLOWED_CHANNEL_IDS=123456789012345678,987654321098765432
```

Replace the example IDs with actual authorized Discord
channel IDs. Separate multiple IDs with commas.

Apply configuration changes using the container
recreation procedure in Section 8.4.

#### Authorization Behavior

| Configuration | Expected Behavior |
| --- | --- |
| Production mode with valid channel IDs | Accepts requests only in authorized channels. |
| Production mode with an empty channel list | Silently ignores requests from all channels. |
| Production mode with invalid channel IDs | Ignores invalid IDs and retains valid IDs. |
| Test mode | Bypasses application-level channel authorization. |

Channel IDs must be positive integers.

Invalid channel IDs generate a warning beginning with:

```text
Invalid Discord channel ID configuration:
```

Discord server and channel permissions remain
applicable in both operating modes.

#### Channel Authorization Test Scenarios

Begin testing with `TEST_MODE=false` and valid
authorized channel IDs.

The bot must have permission to receive messages in
the testing channels to verify application-level
authorization independently of Discord permissions.

| Test | Procedure | Expected Result |
| --- | --- | --- |
| Authorized channel | Submit `!ask What is Python?` in an authorized channel. | AI-generated response returned. |
| Unauthorized channel | Submit `!ask What is Linux?` in an unauthorized channel. | Request silently ignored. |
| Unauthorized local responses | Submit `!ask hello`, `!ask thanks`, and `!ask help` in an unauthorized channel. | All commands silently ignored. |
| Multiple authorized channels | Configure multiple valid channel IDs and submit questions in each channel. | Requests accepted in each authorized channel. |
| Empty authorization list | Set `ALLOWED_CHANNEL_IDS=` and submit a valid command. | All production requests silently ignored. |
| Invalid channel configuration | Configure a valid channel ID and an invalid value. | Invalid value ignored, warning logged, and valid channel remains authorized. |
| Unauthorized request cooldown | Submit an unauthorized request immediately followed by an authorized request. | Unauthorized request does not initiate a cooldown; authorized request accepted if other restrictions permit. |
| Test mode bypass | Set `TEST_MODE=true` and submit a standard question in an unauthorized channel. | Predefined test-mode response returned without AI inference. |

Allow the configured cooldown to expire between
accepted requests, except when explicitly testing
cooldown behavior.

Apply configuration changes before each applicable
test using Section 8.4.

Perform configuration tests only in an isolated
testing deployment or during approved maintenance.

Restore production mode and the original authorized
channel configuration after completing testing.

#### Unauthorized Request Protection

Unauthorized requests must not:

- Generate Discord responses.
- Return built-in local responses.
- Submit requests to Ollama.
- Initiate user cooldowns.
- Occupy concurrent AI request slots.

If no valid channel IDs are configured, production
requests are silently ignored in all channels.

#### Channel Authorization Verification Checklist

- [ ] Authorized channels accept valid requests.
- [ ] Unauthorized channels silently ignore requests.
- [ ] Unauthorized local responses are ignored.
- [ ] Multiple authorized channels function correctly.
- [ ] Empty channel configuration restricts all production requests.
- [ ] Invalid channel IDs are ignored and warnings logged.
- [ ] Unauthorized requests do not contact Ollama.
- [ ] Unauthorized requests do not initiate cooldowns.
- [ ] Unauthorized requests do not occupy AI request slots.
- [ ] Test mode bypasses channel authorization.
- [ ] Original production configuration restored.

#### Security Considerations

Use production mode during normal operation and
authorize only administrator-approved channels.

Periodically review authorized channel IDs, remove
obsolete entries, and repeat authorization testing
after configuration changes.

Application-level channel authorization supplements
Discord permissions rather than replacing them.

See Section 10.1 for additional security requirements.

#### Testing Status

Channel authorization has been verified through
automated testing and previous live Discord testing.

Final channel authorization testing of the updated
application remains required before production deployment.

For NVIDIA GPU deployments, include both Compose files
in applicable Docker Compose commands.

Continue to Section 9.6 for concurrent request testing.

### 9.6 Concurrent Request Testing

Concurrent request protection limits simultaneous AI
requests and prevents individual users from submitting
overlapping AI requests.

#### Concurrent Request Configuration

Configure the following values in the private `.env` file:

```env
TEST_MODE=false
MAX_CONCURRENT_REQUESTS=1
```

| Configuration | Application Behavior |
| --- | --- |
| Positive integer | Uses the configured limit. |
| Zero | Uses the default limit of 1. |
| Negative integer | Uses the default limit of 1. |
| Invalid value | Uses the default limit of 1. |
| Missing configuration | Uses the default limit of 1. |

Invalid values generate the following warning:

```text
Invalid MAX_CONCURRENT_REQUESTS configuration. Using default limit of 1.
```

Apply configuration changes using Section 8.4.

#### Concurrent Request Test Scenarios

Begin testing in production mode with a concurrent
request limit of one.

Use authorized Discord channels and allow applicable
user cooldowns to expire before testing.

| Test | Procedure | Expected Result |
| --- | --- | --- |
| Global request limit | Submit AI questions from two separate accounts while the first request remains active. | First request accepted; second request receives the AI busy response. |
| Request slot availability | Wait for the active request to finish and submit another question. | Next eligible request accepted. |
| Overlapping user requests | Submit another AI question from the same account while its original request remains active and its cooldown has expired. | Overlapping request rejected. |
| Local responses | Submit `!ask help` from a second account while an AI request is active. | Built-in help response returned without occupying an AI request slot. |
| Request failure | Perform the controlled AI failure and recovery test in Section 9.4. | Error handled and active request slot released. |
| Multiple concurrent requests | Set the limit to 2 and submit overlapping AI questions from three separate accounts. | First two requests accepted; third request receives the AI busy response. |
| Test mode | Enable test mode and submit standard questions from separate accounts. | Predefined responses returned without AI concurrency restrictions. |

Perform configuration changes and failure testing only
in an isolated testing deployment or during approved
maintenance.

Test multiple concurrent requests only when the
Ollama host has sufficient resources.

Restore the original production configuration after
completing testing.

#### Expected Application Responses

Global concurrent request limit reached:

```text
The AI is currently busy. Please try again shortly.
```

Individual user already has an active request:

```text
You already have an AI request in progress.
```

Cooldown restrictions are evaluated before AI
concurrency restrictions.

If the original request finishes before the cooldown
expires, overlapping request protection cannot be
reliably verified through that live test.

Automated testing also covers this behavior.

#### Concurrent Request Implementation

The application maintains a set of active Discord
user IDs to track AI requests.

The request processing sequence is:

1. Verify channel authorization and question content.
2. Check the user's request cooldown.
3. Process applicable built-in local responses.
4. Check individual and global AI request limits.
5. Record the accepted request.
6. Register the active AI request.
7. Process the request using Ollama.
8. Return the response to Discord.
9. Release the active request slot.

The application uses `asyncio.to_thread()` to process
synchronous Ollama requests without blocking the
Discord event loop.

A `finally` block releases active request slots
after successful or failed request processing.

Rejected AI requests do not initiate new cooldowns
or occupy active request slots.

#### Concurrent Request Limitations

- Active request information is stored in memory.
- Application restarts clear active request records.
- Concurrency limits apply to a single bot instance.
- Rejected requests are not placed in a waiting queue.
- Increasing concurrency may increase resource usage.
- Ollama may queue requests instead of processing them
  simultaneously.
- Asynchronous cancellation may release an application
  request slot before its worker thread finishes.

The recommended initial production limit is one
concurrent AI request.

Evaluate server performance before increasing this limit.

#### Concurrent Request Verification Checklist

- [ ] Global concurrent request limit verified.
- [ ] AI busy response verified.
- [ ] Overlapping user request protection verified.
- [ ] Completed requests release active slots.
- [ ] Failed requests release active slots.
- [ ] Rejected requests do not initiate cooldowns.
- [ ] Local responses remain available during AI processing.
- [ ] Invalid configuration uses the default limit.
- [ ] Multiple concurrent requests verified, if applicable.
- [ ] Test mode bypasses AI concurrency restrictions.
- [ ] Original production configuration restored.

#### Testing Status

Concurrent request protection and request slot
management have been verified through automated testing.

Final live concurrency testing of the updated
application remains pending.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

See Section 11.8 for concurrency troubleshooting.

### 9.7 Testing Status

The following results reflect the project testing
status as of December 5, 2026.

#### Completed Automated Testing

| Validation | Result |
| --- | --- |
| Discord bot test suite | 68 passing checks. |
| Ollama client test suite | 12 passing tests. |
| Combined automated checks | 80 of 80 passed. |
| Python syntax validation | Passed. |
| Dependency verification | Passed. |
| Missing and whitespace-only token protection | Passed. |
| Discord mention protection | Passed. |
| Testing with TEST_MODE=false | 68 passing checks. |
| Git whitespace validation | Passed. |

See Section 9.1 for automated testing commands,
test coverage, and testing limitations.

#### Previous Live Integration Testing

Earlier application versions successfully demonstrated:

- Discord authentication and connectivity.
- Command processing and test mode responses.
- Built-in greeting, gratitude, and help responses.
- Uppercase and punctuation normalization.
- Empty command handling.
- Request cooldown protection.
- Live Ollama integration.
- Production channel authorization.

Previous results do not replace final testing
of the updated application.

#### Final Validation Requirements

| Validation Category | Reference | Status |
| --- | --- | --- |
| Automated regression testing | Section 9.1 | Pending |
| Docker configuration, image build, and startup | Sections 8.1 and 8.3 | Pending |
| Ollama health check | Section 8.1 | Pending |
| Custom Helpbot model recreation | Section 8.2 | Pending |
| Container security verification | Section 8.6 | Pending |
| Persistent model storage | Section 8.5 | Pending |
| Discord connectivity and other-bot filtering | Section 9.2 | Pending |
| Request cooldown protection | Section 9.3 | Pending |
| Production AI integration | Section 9.4 | Pending |
| Educational prompt, accuracy, and formatting | Section 9.4 | Pending |
| AI connection failure and recovery | Section 9.4 | Pending |
| Channel authorization | Section 9.5 | Pending |
| Concurrent request protection | Section 9.6 | Pending |
| Clean Windows 11 deployment | Sections 5 through 9 | Pending |
| NVIDIA GPU deployment | Sections 7 and 8 | Pending, if applicable |
| Deployment documentation verification | Deployment guide | Pending |

#### Known Limitations

| Category | Limitation |
| --- | --- |
| AI accuracy | Responses may contain inaccurate or incomplete information. |
| Educational guidelines | Prompt instructions do not guarantee consistent compliance. |
| Response length | The output token limit may truncate longer responses. |
| Performance | CPU inference and large context lengths may increase response times and memory requirements. |
| Application state | Cooldown and active request information is stored in memory. |
| Concurrency | Request limits apply to a single bot instance. |
| Request cancellation | Worker threads may continue after an application request slot is released. |
| Reproducibility | The Ollama Docker image uses the latest tag. |
| Automated testing | Simulated tests do not independently verify live infrastructure or external services. |

#### Final Acceptance Criteria

Before approving production deployment, verify that:

- [ ] All automated tests, syntax checks, and dependency checks pass.
- [ ] All applicable infrastructure checks in Section 8.6 pass.
- [ ] All applicable live application tests in Sections 9.2 through 9.6 pass.
- [ ] Deployment documentation matches actual procedures.
- [ ] Confidential configuration values are protected.
- [ ] Testing results are recorded in the development log.
- [ ] Remaining limitations are documented.
- [ ] Required deployment approval has been obtained.

#### Testing Documentation

Record testing activities in `docs/development-log.md`.

Each testing record should include:

- Testing date and Git commit.
- Testing environment and host operating system.
- Docker and Python versions, where applicable.
- Test description and expected result.
- Actual result and pass or fail status.
- Identified issues and corrective actions.
- Remaining validation requirements.

Investigate failed tests and repeat them after
implementing corrective changes.

#### Current Project Readiness

As of December 5, 2026, the application has passed
80 automated checks and additional standalone
security validation.

Previous live integration testing demonstrated
successful Discord and Ollama communication.

The application is undergoing final documentation
review and deployment validation.

Production readiness remains unverified until all
applicable final validation requirements have been
completed and required approval has been obtained.

## 10. Security and Maintenance

### 10.1 Application Security

The CPT Discord Help Bot implements application,
container, and configuration security controls
to protect confidential information, restrict
unauthorized access, and reduce system privileges.

#### Credential Protection

- Store confidential credentials in the private `.env` file.
- Never commit the private `.env` file to GitHub.
- Restrict access to confidential configuration files.
- Never expose credentials in screenshots, logs,
  documentation, or support requests.
- Maintain secure configuration backups.
- Reset compromised Discord bot tokens immediately.

Missing or whitespace-only Discord bot tokens cause
the application to terminate before connecting to Discord.

See Sections 6.6 and 10.4 for configuration protection
and backup procedures.

#### Docker Container Security

| Security Control | Purpose |
| --- | --- |
| Non-root application user | Reduces application privileges. |
| Read-only root filesystem | Restricts filesystem modifications. |
| Dropped Linux capabilities | Removes unnecessary capabilities. |
| No-new-privileges setting | Prevents additional privilege acquisition. |
| Restricted build context | Excludes confidential and unnecessary files. |
| Explicit application file copying | Limits files included in the image. |
| Runtime environment configuration | Supplies credentials without embedding them during the build. |

The Discord bot runs as `appuser` with UID 10001.

These controls apply specifically to the Discord
bot container. See Section 8.6 for verification.

#### Docker Build Security

The `.dockerignore` file excludes confidential
and unnecessary files from the build context.

The Dockerfile explicitly copies required application
files rather than the entire repository.

Review both files whenever application requirements change.

Earlier application images may contain confidential
configuration files if those files were present
during previous builds.

If credential exposure is suspected, follow the
incident response procedures in Section 10.6.

Removing an affected image does not invalidate
previously exposed credentials.

#### Discord Security

Administrators must grant only the permissions
required for application operation and avoid
granting Administrator permissions.

| Application Control | Purpose |
| --- | --- |
| Bot message filtering | Ignores messages from itself and other bots. |
| Mention protection | Disables automatic user, role, everyone, and reply mentions. |
| Channel authorization | Restricts production requests to approved channels. |
| Empty authorization list | Prevents all production requests. |
| Unauthorized request handling | Silently ignores unauthorized requests. |

Disable test mode during normal production operation.

Periodically review Discord permissions and authorized
channel IDs.

See Sections 4 and 9.5 for configuration and testing.

#### AI Server and Network Security

The Discord bot communicates with Ollama using
the dedicated Docker bridge network `llm_project_net`.

The default Compose configuration does not publish
the Ollama API port to the host.

- Avoid exposing the Ollama API publicly.
- Avoid unnecessary Docker port mappings.
- Restrict access to the Docker host and administration tools.
- Review network configuration after deployment changes.
- Maintain appropriate host-level firewall protection.

The bridge network does not replace host-level
security controls and is not configured with
Docker's `internal: true` setting.

#### Application Resource Protection

Recommended initial production configuration:

```env
TEST_MODE=false
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

Resource protection includes:

- Per-user request cooldowns.
- Global concurrent AI request limits.
- Individual active request tracking.
- Production channel authorization.
- Built-in local responses.
- HTTP timeouts and controlled error handling.

These controls reduce unnecessary resource usage
but do not guarantee protection against resource exhaustion.

See Sections 9.3 and 9.6 for verification procedures.

#### AI Response Security and Privacy

- Never submit passwords, tokens, or API keys.
- Avoid submitting confidential personal information.
- Verify AI-generated technical instructions before use.
- Exercise caution with destructive system commands.
- Treat AI responses as educational assistance.

The custom Helpbot prompt influences model behavior
but does not provide a guaranteed security boundary.

AI inference occurs locally through Ollama, but
Discord messages are transmitted through Discord's
online communication platform.

The complete application is therefore not entirely offline.

#### Dependency and Software Security

Maintain supported versions of the host operating
system, Docker, Python, Ollama, application dependencies,
and applicable NVIDIA software.

Python dependencies are pinned in `requirements.txt`.

The Ollama Docker image currently uses the `latest`
tag. Consider pinning a specific version or image
digest to improve deployment reproducibility.

Review and test software updates before applying
them to production using Section 10.2.

#### Security Verification Checklist

- [ ] Confidential credentials and backups protected.
- [ ] Sensitive files excluded from Git and Docker builds.
- [ ] Discord permissions follow least privilege.
- [ ] Production channel authorization configured.
- [ ] Test mode disabled for production.
- [ ] Cooldown and concurrency protection verified.
- [ ] Mention protection and bot filtering verified.
- [ ] Container security verified using Section 8.6.
- [ ] Ollama API not publicly exposed.
- [ ] Host software and dependencies maintained.
- [ ] Security validation results documented.

#### Security Validation Status

Application-level security controls have been verified
through automated testing and additional standalone checks.

Container-level security controls are configured
but require final verification on the target Docker host.

Repeat security reviews periodically and after
significant application or infrastructure changes.

See Section 10.6 for security incident response.

### 10.2 Update the Application

Perform application updates during an approved
maintenance period to minimize service interruptions
and reduce deployment risks.

#### Pre-Update Checklist

- [ ] Review proposed repository changes.
- [ ] Notify users of planned service interruptions.
- [ ] Securely back up the private `.env` file.
- [ ] Review new configuration requirements.
- [ ] Record the currently deployed Git commit.
- [ ] Verify available disk space.
- [ ] Establish a recovery plan.
- [ ] Allow active AI requests to complete.

#### Review Available Updates

Run the following commands from the project root:

```bash
git status
git branch --show-current
git rev-parse HEAD
git fetch origin
git log --oneline HEAD..origin/main
git diff --stat HEAD origin/main
git diff HEAD origin/main
```

Record the current Git commit for recovery purposes.

Verify that the working directory is clean and review
all proposed changes before proceeding.

Do not discard uncommitted changes without reviewing them.

#### Stop and Update the Application

After reviewing the proposed updates, stop the
Discord bot container:

```bash
docker compose stop bot
```

The Ollama container may remain running unless
Ollama maintenance is required.

For deployments using the main branch, confirm that
the current branch is `main` before running:

```bash
git pull --ff-only origin main
```

The fast-forward-only option prevents unexpected
merge commits.

Investigate conflicting changes or divergent branches
before continuing with the update.

#### Review Environment Configuration

Compare the updated `.env.example` file with the
existing private `.env` file.

Verify the following settings:

- Required environment variables.
- Discord credentials and authorized channel IDs.
- Ollama server address and model configuration.
- Test mode and production settings.
- Request cooldown and concurrency limits.

Never overwrite the private `.env` file with
the example configuration.

See Section 6 for environment configuration requirements.

#### Update Dependencies and Run Tests

Activate the local Python virtual environment
and install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Complete all automated tests, syntax validation,
and dependency checks described in Section 9.1.

Do not deploy an update when required tests fail.

Validate the Docker Compose configuration using
Section 8.1 before rebuilding the application.

#### Update Ollama and the Custom Model

If an Ollama image update is required:

```bash
docker compose pull project_ollama
docker compose up -d project_ollama
```

Wait until Ollama reports a healthy status.

The Ollama image uses the `latest` tag. Review
image changes before updating because newer versions
may introduce compatibility or behavior changes.

Ollama image updates are not required for every
Python application update.

If the Modelfile or base model requirements have
changed, follow Section 8.2 to download the required
base model, recreate Helpbot, and verify model behavior.

#### Rebuild and Verify the Application

After successful testing and configuration validation:

```bash
docker compose up -d --build bot
docker compose ps
docker compose logs --tail 100 bot
```

Complete the applicable infrastructure verification
and application tests described in Sections 8.6 and 9.

Confirm that the intended production configuration
has been restored before returning the application
to normal operation.

#### Update Recovery and Rollback

If an update introduces significant errors:

1. Stop the affected application container.
2. Review application logs and test results.
3. Identify the cause of the failure.
4. Determine whether correction or rollback is required.
5. Restore the previously verified application version.
6. Restore compatible environment configuration.
7. Restore the previous Ollama image or model if required.
8. Rebuild and restart the application.
9. Repeat deployment and application verification.

Use the previously recorded Git commit to identify
the earlier application source version.

Git rollback alone does not restore Docker images,
private configuration, or persistent Ollama model data.

Avoid destructive Git commands, forced repository
updates, and Docker volume removal during recovery.

See Section 10.4 for backup and recovery requirements.

#### Update Documentation

Record the following information in the development
or maintenance log:

- Update date and responsible administrator.
- Previous and updated Git commits.
- Application and dependency changes.
- Docker image and AI model changes.
- Automated and live testing results.
- Identified issues and corrective actions.
- Final application status.

See Section 10.7 for maintenance documentation requirements.

For NVIDIA GPU deployments, include both Compose files
in applicable Docker Compose commands.

### 10.3 Routine Maintenance

Routine maintenance helps maintain application
availability, security, performance, and reliability.

Authorized administrators should establish a maintenance
schedule appropriate for the deployment environment,
application usage, and organizational requirements.

#### Recommended Maintenance Schedule

| Frequency | Maintenance Activities |
| --- | --- |
| Daily | Verify Discord bot availability, container status, and Ollama health. |
| Weekly | Review application logs, disk space, container resource usage, and operating system security updates. |
| Monthly | Review Python dependencies, Docker, Compose, Ollama images, Discord permissions, authorized channels, AI performance, response accuracy, formatting, container security, and persistent model storage. |
| Quarterly | Review backup and recovery procedures, hardware capacity, administrator access, security requirements, and application limitations. |
| After application changes | Run automated tests and verify dependency compatibility. |
| After deployment changes | Verify live application functionality. |
| Before application updates | Securely back up configuration. |
| After configuration changes | Review deployment documentation. |
| After suspected credential exposure | Review credential security and follow incident response procedures. |

Administrators may adjust these recommended frequencies
according to operational and security requirements.

#### Daily Maintenance

Verify container status:

```bash
docker compose ps
```

Confirm that:

- The Discord bot appears online.
- Both application containers are running.
- Ollama reports a healthy status.
- No unexpected container restarts have occurred.
- Authorized requests receive appropriate responses.

Investigate unexpected service interruptions.

#### Weekly Maintenance

| Command | Purpose |
| --- | --- |
| `docker compose logs --since 168h bot` | Review Discord bot logs from the previous seven days. |
| `docker compose logs --since 168h project_ollama` | Review Ollama logs from the previous seven days. |
| `docker stats --no-stream` | Review container resource usage. |
| `docker system df` | Review Docker storage usage. |

Investigate recurring errors, AI connection failures,
unexpected container behavior, excessive resource
usage, and insufficient disk space.

Review operating system security updates before
applying them to the production host.

See Section 10.5 for additional resource monitoring.

#### Monthly Maintenance

Review installed AI models:

```bash
docker compose exec project_ollama ollama list
```

From the activated local Python virtual environment,
verify dependencies and review available updates:

```bash
python -m pip check
python -m pip list --outdated
```

Review the following areas:

| Category | Review Requirements |
| --- | --- |
| Software | Python dependencies, Docker Engine or Docker Desktop, Compose, Ollama image, and host operating system. |
| GPU support | NVIDIA drivers and container tools, if applicable. |
| Discord security | Bot permissions and authorized channel IDs. |
| Container security | Application security settings and persistent model storage. |
| AI performance | Response times, resource usage, and model suitability. |
| AI response quality | Accuracy, educational prompt effectiveness, and Discord formatting. |

Evaluate software updates before installation.

Do not automatically upgrade production dependencies
or container images without compatibility testing.

See Section 10.2 for application update procedures.

#### Quarterly Maintenance

- Review backup completeness and availability.
- Test recovery procedures in an isolated environment.
- Review hardware capacity and AI model suitability.
- Review security requirements and administrator access.
- Review known application limitations.
- Review deployment and maintenance documentation.
- Document identified issues and recommended improvements.

See Section 10.4 for backup and recovery requirements.

#### Maintenance After Application Changes

After modifying application source code, dependencies,
or deployment configuration, complete the applicable
validation procedures:

| Validation Activity | Reference |
| --- | --- |
| Automated testing, syntax, and dependency checks | Section 9.1 |
| Docker Compose configuration validation | Section 8.1 |
| Container rebuilding and startup | Sections 8.3 and 8.4 |
| Container security and deployment verification | Section 8.6 |
| Live application testing | Sections 9.2 through 9.6 |
| Application updates and log review | Section 10.2 |
| Documentation and maintenance records | Section 10.7 |

Investigate failed validation checks before returning
the application to normal production operation.

#### Log Maintenance

The application produces operational logs through
Python logging and Docker container output.

Administrators should:

- Review logs for recurring errors.
- Monitor Docker log storage usage.
- Configure appropriate Docker log rotation.
- Protect logs containing confidential information.
- Follow organizational log retention requirements.
- Avoid sharing unreviewed logs publicly.

Log retention and rotation settings should reflect
available host storage and organizational requirements.

Docker log rotation is a recommended administrative
control and must be configured and verified separately.

#### Maintenance Precautions

- Coordinate maintenance with authorized administrators.
- Notify users before planned service interruptions.
- Allow active AI requests to complete before shutdown.
- Back up confidential configuration before updates.
- Avoid unnecessary container restarts.
- Protect persistent Ollama model storage.
- Avoid untested production software updates.
- Verify application functionality after maintenance.
- Record maintenance activities and corrective actions.

For NVIDIA GPU deployments, include both Compose files
in applicable Docker Compose commands.

#### Maintenance Responsibility

Routine maintenance must be performed by an authorized
application or system administrator.

Record significant maintenance activities, identified
issues, corrective actions, and verification results
in the project maintenance or development log.

See Section 10.7 for documentation requirements.

### 10.4 Configuration Backup

Regular backups protect the application against
configuration loss, unsuccessful updates, hardware
failures, and accidental data removal.

#### Required Backup Resources

| File or Resource | Backup Location |
| --- | --- |
| `.env` | Encrypted private storage |
| `.env.example` | GitHub repository |
| `compose.yaml` | GitHub repository |
| `compose.gpu.yaml` | GitHub repository |
| `Dockerfile` | GitHub repository |
| `.dockerignore` | GitHub repository |
| `requirements.txt` | GitHub repository |
| `modelfiles/helpbot_modelfile.txt` | GitHub repository |
| Python source and automated test files | GitHub repository |
| Project documentation | GitHub repository |
| `ollama-data` | Separate secure volume backup, when required |

GitHub protects committed and pushed project files
against local file loss but does not replace a
complete backup and recovery strategy.

#### Private Environment Configuration

The private `.env` file contains deployment-specific
settings, including Discord credentials, authorized
channels, operating mode, Ollama configuration,
request cooldowns, and concurrency limits.

Administrators must:

- Encrypt backups containing confidential credentials.
- Restrict access to authorized administrators.
- Maintain current backups after configuration changes.
- Never upload private configuration to public repositories.
- Never share credentials through unsecured channels.

The `.env.example` template does not replace
a private `.env` backup.

Verify that Git ignores the private configuration:

```bash
git check-ignore .env
```

Expected output:

```text
.env
```

Verify that the file is not tracked:

```bash
git ls-files -- .env
```

Expected result: no output.

These checks do not establish whether credentials
were exposed in previous commits or Docker images.

See Sections 6.6 and 10.6 for additional credential
protection and incident response procedures.

#### Deployment Version Records

Record the following information after each deployment:

| Information | Verification Command or Record |
| --- | --- |
| Deployment date | Administrative record |
| Git commit | `git rev-parse HEAD` |
| Host operating system and version | Host system information |
| Docker version | `docker version` |
| Docker Compose version | `docker compose version` |
| Python runtime version | `docker compose exec bot python --version` |
| Ollama version | `docker compose exec project_ollama ollama --version` |
| Base and custom model identifiers | `docker compose exec project_ollama ollama list` |
| Ollama image identifier | `docker inspect --format '{{.Image}}' project_ollama` |
| CPU or GPU configuration | Deployment configuration record |
| Persistent volume name | Docker volume information |
| Deployment-specific requirements | Administrative record |

Do not include confidential credentials in
deployment records.

#### Persistent Ollama Model Backup

The Docker named volume defined as `ollama-data`
stores downloaded base models and customized AI
model data.

A separate volume backup may be appropriate when:

- Internet access is limited.
- Model downloads require significant time.
- Previous model versions must be preserved.
- The deployment is being migrated to another host.
- Organizational recovery requirements require it.

Use an approved Docker volume backup procedure.

Stop model-related write activity before creating
a consistent backup and verify sufficient storage
is available.

The custom Helpbot model can normally be recreated
using the repository Modelfile when the required
base model remains available.

See Sections 8.2 and 8.5 for model preparation
and persistent storage procedures.

#### Recommended Backup Schedule

| Frequency | Backup Activity |
| --- | --- |
| After configuration changes | Back up the private `.env` file. |
| After verified application changes | Commit and push project files. |
| After each deployment | Record deployment information. |
| After model changes | Back up custom model configuration. |
| Before major updates or migration | Back up persistent model data, when required. |
| Before application updates | Complete a configuration backup. |
| Quarterly | Verify backup integrity and test recovery procedures. |

Adjust backup frequencies according to organizational
requirements and deployment risks.

#### Application Recovery Procedure

| Step | Recovery Activity | Reference |
| --- | --- | --- |
| 1 | Prepare a supported host operating system. | Section 3 |
| 2 | Install Docker and Docker Compose. | Section 7 |
| 3 | Restore the previously verified project version. | Section 5 |
| 4 | Restore private environment configuration. | Section 6 |
| 5 | Verify Discord token and channel authorization. | Sections 4 and 6 |
| 6 | Validate Compose configuration and start Ollama. | Section 8.1 |
| 7 | Restore model storage or recreate required models. | Sections 8.2 and 8.5 |
| 8 | Build and start the Discord bot. | Section 8.3 |
| 9 | Verify deployment and container security. | Section 8.6 |
| 10 | Complete automated and live application testing. | Section 9 |
| 11 | Restore approved production configuration. | Section 6.5 |
| 12 | Record recovery results. | Section 10.7 |

Do not start a recovered Discord bot instance
while another active instance is using the same
bot token.

#### Backup Verification Checklist

- [ ] Private environment configuration backed up.
- [ ] Confidential backups encrypted and protected.
- [ ] Application source code committed and pushed.
- [ ] Docker and custom model configuration backed up.
- [ ] Deployed Git commit recorded.
- [ ] Software and model versions recorded.
- [ ] Persistent model backup requirements reviewed.
- [ ] Backup integrity verified.
- [ ] Recovery procedures documented.
- [ ] Recovery testing performed when appropriate.

#### Backup and Recovery Limitations

Git repository backups do not include private
environment files, Docker images, or persistent
Ollama model data unless backed up separately.

Recording software versions and image identifiers
does not guarantee their future availability.

Test backup and recovery procedures in an isolated
environment before relying on them for production
recovery.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

### 10.5 Resource Monitoring

Resource monitoring helps administrators maintain
application performance, identify infrastructure
limitations, and prevent excessive resource usage.

Ollama resource requirements depend on the selected
AI model, available hardware, and application workload.

#### Resources to Monitor

| Resource | Monitoring Purpose |
| --- | --- |
| CPU utilization | Identify excessive processing workload. |
| Memory utilization | Identify memory pressure. |
| GPU utilization | Verify GPU acceleration. |
| GPU memory | Identify insufficient video memory. |
| Available disk space | Maintain sufficient storage. |
| AI response times | Identify performance degradation. |
| Concurrent AI requests | Evaluate workload and request limits. |
| Application errors | Identify application failures. |
| Discord connectivity | Verify application availability. |
| Container health | Identify unhealthy services. |
| Network activity | Identify communication problems. |
| Docker log storage | Prevent excessive log-related disk usage. |

#### Docker Container Monitoring

| Command | Purpose |
| --- | --- |
| `docker compose ps` | Display current container status. |
| `docker compose ps -a` | Include stopped containers. |
| `docker stats` | Continuously monitor container resources. |
| `docker stats --no-stream` | Display a single resource report. |
| `docker system df` | Review Docker storage usage. |
| `docker system df -v` | Display detailed storage information. |
| `docker compose exec project_ollama ollama list` | Review installed AI models. |

Docker statistics include CPU utilization, memory
usage and limits, network activity, block input
and output, and process counts.

Review container status for unexpected shutdowns,
unhealthy services, repeated restarts, missing
containers, and startup failures.

Press Ctrl+C to exit continuous monitoring.

Docker statistics do not provide detailed GPU
utilization or GPU memory information.

See Section 8.4 for additional container management
commands.

#### Host Resource Monitoring

For Linux deployment hosts:

| Command | Purpose |
| --- | --- |
| `free -h` | Display system memory usage. |
| `df -h` | Display available filesystem storage. |
| `top` | Monitor processes and CPU utilization. |

Press `q` to exit the `top` utility.

For Windows 11 deployments, open Task Manager
and select the Performance tab.

Review CPU, memory, disk, network, GPU utilization,
and dedicated GPU memory, where applicable.

Docker Desktop also provides container resource
information through its management interface.

#### NVIDIA GPU Monitoring

For GPU-enabled deployments, verify GPU availability:

```bash
nvidia-smi
```

Monitor GPU resources continuously:

```bash
nvidia-smi -l 2
```

Review GPU utilization, memory usage, temperature,
power consumption, and active processes.

Press Ctrl+C to exit continuous monitoring.

After submitting an AI request, verify Ollama
processing resource allocation:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml exec project_ollama ollama ps
```

Review the PROCESSOR column to determine whether
the loaded model uses CPU, GPU, or both.

GPU monitoring is optional for CPU-only deployments.

#### Persistent Storage Monitoring

Monitor the following storage resources:

- Available host disk space.
- Downloaded AI model sizes.
- Persistent Docker volume usage.
- Docker image storage.
- Docker build cache.
- Container log storage.

Do not remove Docker images, volumes, or model
data without reviewing their purpose and recovery
requirements.

See Sections 8.5 and 10.4 for persistent storage
and backup requirements.

#### AI Performance Monitoring

Submit representative educational questions through
an authorized Discord channel.

Record the approximate time between submitting
a question and receiving the completed response.

Evaluate the following:

- Initial model loading time.
- AI response generation time.
- Overall Discord response time.
- Technical accuracy and educational response quality.
- Discord response formatting.
- Frequency of AI errors and request timeouts.
- Frequency of AI busy responses.

Initial requests may take longer while Ollama
loads the model into available memory.

Response times depend on hardware, model size,
context length, and server workload.

#### Application Log Monitoring

| Command | Purpose |
| --- | --- |
| `docker compose logs --tail 100 bot` | Review recent Discord bot logs. |
| `docker compose logs --tail 100 project_ollama` | Review recent Ollama logs. |
| `docker compose logs -f` | Continuously monitor both services. |

Review logs for connection failures, invalid
configuration warnings, request timeouts, missing
models, empty or invalid responses, unexpected
exceptions, and container startup failures.

Press Ctrl+C to exit continuous log monitoring.

See Section 11 for troubleshooting procedures.

#### Recommended Performance Configuration

Recommended initial production configuration:

```env
TEST_MODE=false
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

| Observed Condition | Recommended Action |
| --- | --- |
| Frequent AI busy responses | Review workload and hardware capacity before increasing concurrency. |
| High memory utilization | Review model size, context length, and concurrency. |
| Slow AI responses | Review CPU or GPU utilization and model configuration. |
| Frequent request timeouts | Investigate performance and connectivity. |
| Low disk space | Review images, models, logs, and storage requirements. |
| Repeated container restarts | Review logs and host resources. |
| GPU not utilized | Verify GPU configuration and driver compatibility. |
| Frequent repeated requests | Review the request cooldown. |

Increasing concurrency may increase CPU, GPU,
and memory requirements.

Evaluate configuration changes individually
and repeat applicable application tests.

Apply environment configuration changes using
the container recreation procedure in Section 8.4.

#### Performance Monitoring Records

Record representative measurements to establish
a deployment performance baseline.

| Metric | Recorded Value |
| --- | --- |
| Monitoring date | |
| Deployed Git commit | |
| Host CPU | |
| Available system memory | |
| GPU model, if applicable | |
| Available GPU memory, if applicable | |
| AI model | |
| Ollama CPU utilization | |
| Ollama memory usage | |
| GPU utilization, if applicable | |
| Available disk space | |
| Initial AI response time | |
| Subsequent AI response time | |
| Request cooldown | |
| Concurrent request limit | |
| Observed application errors | |
| Corrective actions | |

Compare future measurements against the established
baseline to identify performance degradation.

#### Resource Monitoring Checklist

- [ ] Discord connectivity and container status verified.
- [ ] Ollama health status verified.
- [ ] CPU and memory utilization reviewed.
- [ ] GPU utilization reviewed, if applicable.
- [ ] Available disk space and model storage reviewed.
- [ ] AI response times evaluated.
- [ ] Request concurrency evaluated.
- [ ] Application logs reviewed.
- [ ] Performance measurements documented.
- [ ] Identified resource issues investigated.

#### Monitoring Limitations

The application does not currently provide centralized
performance monitoring, automated resource alerts,
or historical performance dashboards.

Docker and host monitoring utilities provide
point-in-time or continuous measurements but do
not automatically establish long-term trends.

Acceptable resource utilization and response times
depend on the deployment environment.

Administrators should establish performance thresholds
after testing the application on the target hardware.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

### 10.6 Security Incident Response

Security incident response procedures help administrators
identify, contain, investigate, and resolve security
incidents affecting the application.

All incidents must be handled by authorized administrators
in accordance with organizational security policies.

#### Potential Security Incidents

| Category | Examples |
| --- | --- |
| Credential exposure | Compromised Discord tokens or credentials exposed through Git or Docker images. |
| Configuration security | Unauthorized access to or modification of private configuration files. |
| Discord security | Unauthorized bot activity or unexpected permission changes. |
| AI server security | Unauthorized Ollama API access or suspicious AI request activity. |
| Software security | Compromised application dependencies. |
| Host security | Unauthorized access to the deployment host. |

#### Initial Incident Response

1. Identify the affected application components.
2. Notify the responsible administrator.
3. Contain affected services.
4. Preserve relevant incident information.
5. Reset or revoke compromised credentials.
6. Investigate and correct the source of the incident.
7. Verify application configuration and security.
8. Complete automated and live verification.
9. Restore approved application operation.
10. Document the incident and corrective actions.

#### Incident Containment

Stop affected services when necessary:

| Command | Purpose |
| --- | --- |
| `docker compose stop bot` | Suspend Discord bot operation. |
| `docker compose stop` | Suspend both application services. |

Stopping containers does not remove persistent
Ollama model data.

Do not delete containers, images, logs, build caches,
or persistent volumes before determining whether
they contain information required for investigation.

#### Compromised Discord Bot Token

If a Discord bot token is exposed or suspected
of being compromised:

1. Stop the Discord bot application.
2. Reset the token through the Discord Developer Portal.
3. Securely store the replacement token.
4. Update `DISCORD_TOKEN` in the private `.env` file.
5. Investigate and correct the source of exposure.
6. Verify Discord permissions and authorized channels.
7. Complete the applicable recovery checks.
8. Recreate the bot container using Section 8.4.

See Section 4.11 for Discord token configuration.

Never reuse a compromised token.

Removing an exposed token from a file, repository,
or Docker image does not invalidate that token.

#### Git Repository Credential Exposure

If confidential credentials are committed to Git:

- Immediately reset or revoke exposed credentials.
- Remove confidential information from current files.
- Verify repository ignore and tracking configuration.
- Investigate exposure within Git history.
- Review repository access and distribution.
- Coordinate history remediation with the repository
  administrator and project collaborators.
- Document the exposure and corrective actions.

Use the Git verification commands in Section 10.4.

Current Git ignore and tracking checks do not
establish whether credentials exist in earlier commits.

#### Docker Image Credential Exposure

Earlier application images may contain confidential
configuration files if those files were included
during the Docker build process.

If image credential exposure is suspected:

1. Immediately reset affected credentials.
2. Identify potentially affected Docker images.
3. Determine whether affected images were distributed.
4. Review the Dockerfile and `.dockerignore`.
5. Correct the source of exposure.
6. Rebuild the application using secured configuration.
7. Verify that replacement images exclude confidential files.
8. Remove affected images and build caches when authorized
   and safe to do so.

Review available Docker images:

```bash
docker image ls
```

Rebuild the bot image after correcting the exposure:

```bash
docker compose build --no-cache bot
```

Rebuilding does not automatically remove previous
Docker images or build caches.

Preserve investigation evidence before removing
affected resources.

See Section 10.1 for application security controls.

#### Unauthorized Discord Activity

Investigate the following:

- Discord bot permissions.
- Authorized Discord channel IDs.
- Production operating mode.
- Available Discord audit logs.
- Application logs and unexpected responses.
- Unnecessary permissions.
- Potential bot token exposure.

Verify the recommended production configuration:

```env
TEST_MODE=false
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

Verify that `ALLOWED_CHANNEL_IDS` contains only
administrator-approved channel IDs.

Remove unnecessary permissions and reset the
bot token if unauthorized access is suspected.

#### Unauthorized Ollama Access

Review the following areas:

| Area | Investigation |
| --- | --- |
| Docker networking | Review network configuration and published ports. |
| Host security | Review firewall configuration and host access. |
| Ollama logs | Investigate unexpected API activity. |
| Resource utilization | Investigate unexpected AI processing workloads. |
| API exposure | Identify and remove unauthorized network access. |

The default deployment uses a dedicated Docker
bridge network without publishing the Ollama API
port directly to the host.

The network is not configured with Docker's
`internal: true` setting.

See Sections 10.1 and 10.5 for network security
and resource monitoring requirements.

#### Incident Investigation

Run applicable diagnostic commands:

| Command | Purpose |
| --- | --- |
| `docker compose logs --tail 200 bot` | Review recent Discord bot logs. |
| `docker compose logs --tail 200 project_ollama` | Review recent Ollama logs. |
| `docker compose ps -a` | Review container status. |
| `git status` | Identify working directory changes. |
| `git rev-parse HEAD` | Identify the deployed Git commit. |
| `git log -10 --oneline` | Review recent repository changes. |

Also review available host operating system logs,
Discord audit logs, and deployment records.

Preserve relevant evidence in secure private storage.

Do not expose confidential credentials in incident
reports, screenshots, or publicly shared logs.

#### Application Recovery

Before restoring normal application operation,
verify the following requirements:

| Recovery Requirement | Reference |
| --- | --- |
| Incident source resolved | Incident investigation |
| Compromised credentials replaced | Section 10.6 |
| Application source integrity verified | Section 10.2 |
| Private configuration verified | Sections 6 and 10.4 |
| Discord permissions and channel authorization verified | Sections 4 and 9.5 |
| Dependencies and automated tests verified | Section 9.1 |
| Docker Compose configuration validated | Section 8.1 |
| Container security verified | Section 8.6 |
| Affected containers rebuilt and restarted | Sections 8.3 and 8.4 |
| Live application functionality verified | Section 9 |

If the deployment host itself may be compromised,
coordinate recovery with the responsible system
administrator before restarting the application.

Do not restore production operation until the
incident has been resolved and applicable recovery
requirements have been satisfied.

#### Security Incident Report

| Incident Information | Recorded Value |
| --- | --- |
| Incident identifier | |
| Date and time detected | |
| Reporting administrator | |
| Incident description | |
| Affected application components | |
| Affected application version | |
| Potential impact | |
| Identified cause | |
| Containment actions | |
| Credentials reset or revoked | |
| Corrective actions | |
| Automated testing results | |
| Live verification results | |
| Recovery date and time | |
| Final incident status | |
| Preventive recommendations | |

Maintain sensitive incident reports in secure
private storage.

Public project documentation must contain only
appropriately sanitized incident summaries.

#### Incident Recovery Checklist

- [ ] Incident reported to the responsible administrator.
- [ ] Affected services contained.
- [ ] Relevant incident information preserved.
- [ ] Compromised credentials reset or revoked.
- [ ] Incident source identified and resolved.
- [ ] Private configuration verified.
- [ ] Discord permissions and channel authorization verified.
- [ ] Docker security settings verified.
- [ ] Automated tests passed.
- [ ] Live application functionality verified.
- [ ] Approved production configuration restored.
- [ ] Incident documented securely.
- [ ] Preventive recommendations reviewed.

#### Incident Response Limitations

The application does not currently include:

- A dedicated intrusion detection system.
- A centralized security monitoring platform.
- An automated security incident response system.

Incident detection and investigation rely on
administrator review, application logs, Discord
security controls, and host-level monitoring.

These procedures supplement organizational security
policies and do not replace formal incident response
requirements.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

See Section 10.7 for maintenance documentation
requirements.

### 10.7 Maintenance Documentation

Accurate maintenance documentation supports application
reliability, deployment consistency, troubleshooting,
administrator training, and future development.

Record all significant development and maintenance
activities in the project development or maintenance log.

#### Project Documentation Files

| File | Purpose |
| --- | --- |
| `README.md` | Project overview, features, configuration, and quick-start instructions. |
| `docs/deployment-guide.md` | Installation, deployment, testing, security, maintenance, and troubleshooting procedures. |
| `docs/development-log.md` | Development activities, application changes, testing results, and resolved issues. |
| `docs/uvdesk-knowledgebase.md` | Application support and knowledge base documentation. |
| `proposal.md` | Original project proposal, objectives, and requirements. |
| `meeting-minutes/` | Historical meetings, decisions, and assigned responsibilities. |
| `.env.example` | Public environment configuration template. |
| `requirements.txt` | Required Python dependencies and versions. |

#### Required Maintenance Records

| Category | Activities to Document |
| --- | --- |
| Application development | Source code changes and dependency updates. |
| Docker deployment | Configuration changes and container image updates. |
| AI integration | AI model and Modelfile changes. |
| Configuration | Environment variables, Discord permissions, and authorized channels. |
| Security | Security improvements and corrective actions. |
| Troubleshooting | Application issues, investigations, and resolutions. |
| Testing | Automated and live integration testing results. |
| Performance | Resource utilization and performance measurements. |
| Recovery | Backup and recovery activities. |
| Project status | Known limitations and outstanding maintenance requirements. |

Never include confidential configuration values
in public maintenance documentation.

#### Maintenance Record Template

| Maintenance Information | Recorded Value |
| --- | --- |
| Maintenance date | |
| Administrator | |
| Maintenance category | |
| Application version | |
| Previous Git commit | |
| Updated Git commit | |
| Reason for maintenance | |
| Affected components | |
| Changes implemented | |
| Configuration changes | |
| Automated testing results | |
| Live testing results | |
| Identified issues | |
| Corrective actions | |
| Remaining limitations | |
| Follow-up requirements | |
| Final application status | |

Include additional information when necessary
to explain maintenance activities.

#### Documentation Update Requirements

| Document | When to Update |
| --- | --- |
| Development log | After significant development, maintenance, testing, or troubleshooting activities. |
| Deployment guide | When technologies, system requirements, installation, configuration, model preparation, startup, testing, security, maintenance, or troubleshooting procedures change. |
| README | When project status, features, architecture, technologies, configuration, quick-start instructions, testing results, limitations, or deployment readiness change. |
| Knowledge base | When support procedures, frequently asked questions, errors, configuration instructions, troubleshooting recommendations, administrator responsibilities, or limitations change. |
| Environment template | When supported environment variables or recommended defaults change. |
| Requirements file | When Python dependency requirements change. |
| Docker documentation | When Dockerfile, build exclusions, Compose configuration, or GPU configuration changes. |
| AI model documentation | When the custom Helpbot Modelfile or Ollama request configuration changes. |
| Historical project records | When significant scope changes require dated revision notes or development log entries. |

Verify that documentation remains consistent with
actual application behavior and configuration.

Avoid unnecessarily duplicating the deployment
guide within the README.

#### Development Log Requirements

Maintain chronological entries containing:

1. Activity date and purpose.
2. Changes implemented.
3. Affected application files.
4. Testing performed.
5. Observed results.
6. Identified issues and limitations.
7. Required follow-up activities.

Preserve previous development and testing records.

Record new testing results in separate dated entries
rather than modifying historical results to reflect
newer application versions.

#### Historical Project Documentation

Preserve the original project proposal and meeting
minutes as historical records of project requirements,
planning decisions, and assigned responsibilities.

Document significant changes to the original project
scope through dated revision notes or development
log entries.

#### Git Version Control

Review repository changes before committing:

```bash
git status
git diff --stat
git diff
git diff --check
```

Follow these version control practices:

- Use descriptive Git commit messages.
- Commit related changes together.
- Review changes before committing.
- Verify that confidential files are excluded.
- Coordinate changes with project collaborators.
- Complete applicable tests before merging.
- Push verified changes to the approved repository.
- Record significant deployment commit identifiers.

Do not commit private environment files, confidential
backups, or sensitive incident reports.

#### Documentation Accuracy

Clearly distinguish between:

| Status | Meaning |
| --- | --- |
| Implemented | The feature or configuration exists in the application. |
| Verified | Testing has demonstrated the expected functionality. |
| Expected | Behavior is documented but may require verification. |
| Pending | Testing or validation remains incomplete. |
| Known limitation | An identified application or deployment restriction. |
| Future improvement | A recommended change not currently implemented. |

Do not report unverified functionality as successfully
tested or production-ready.

#### Documentation Verification Checklist

- [ ] README reflects current application functionality.
- [ ] Deployment guide reflects current procedures.
- [ ] Development log contains recent activities.
- [ ] Knowledge base documentation is current.
- [ ] Environment configuration examples are accurate.
- [ ] Python dependency documentation is accurate.
- [ ] Docker configuration documentation is accurate.
- [ ] AI model documentation is accurate.
- [ ] Automated testing results are documented.
- [ ] Live testing results are documented.
- [ ] Known limitations are documented.
- [ ] Pending validation activities are identified.
- [ ] Historical project records are preserved.
- [ ] Confidential information is excluded.
- [ ] Documentation changes are reviewed.
- [ ] Verified changes are committed to Git.

Review documentation after significant application
changes and before approving production deployment.

## 11. Troubleshooting

### 11.1 Discord Bot Fails to Connect

#### Symptoms

- Discord bot appears offline.
- Bot container repeatedly restarts.
- Application fails during startup.
- Successful connection messages are missing from logs.

#### Possible Causes

| Cause | Recommended Action |
| --- | --- |
| Missing or invalid Discord token | Verify private environment configuration. |
| Environment changes not applied | Recreate the bot container. |
| Message Content Intent disabled | Review Discord application settings. |
| Internet or DNS failure | Verify host and container connectivity. |
| Discord service interruption | Review Discord service status. |
| Container startup failure | Review application logs. |
| Ollama health check failure | Investigate Ollama startup. |

#### Step 1: Verify Container Status and Logs

```bash
docker compose ps -a
docker compose logs --tail 100 bot
docker compose logs --tail 100 project_ollama
```

Review logs for authentication failures, missing
tokens, privileged intent errors, gateway connection
errors, network failures, and unexpected exceptions.

Ollama must report a healthy status before Docker
Compose starts the Discord bot.

See Section 8.1 for Ollama startup requirements.

#### Step 2: Verify Environment Configuration

Confirm that the private `.env` file exists in
the project root and contains a valid `DISCORD_TOKEN`.

Missing or whitespace-only tokens cause the
application to terminate with exit code 1.

Expected error message:

```text
DISCORD_TOKEN is not configured.
```

Never display confidential tokens in terminal output,
screenshots, logs, or support requests.

See Sections 4.11 and 6 for token and environment
configuration procedures.

#### Step 3: Verify Discord Application Configuration

Open the Discord Developer Portal:

https://discord.com/developers/applications

Verify that:

- The correct Discord application is selected.
- The bot token is valid.
- Message Content Intent is enabled.
- The bot is installed on the intended server.
- Required Discord permissions are configured.

Server installation and channel permissions are
required for normal server operation but do not
independently determine whether the bot can
authenticate with Discord.

See Section 4 for Discord server setup.

#### Step 4: Verify Network Connectivity

Confirm that:

- The deployment host has internet access.
- DNS resolution is functioning.
- Firewall rules permit required outbound traffic.
- Docker containers have external network access.
- Discord services are available.

Discord service status:

https://discordstatus.com/

Local Ollama inference does not eliminate the
internet connectivity requirement for Discord.

#### Step 5: Apply Corrective Changes

| Change | Required Command |
| --- | --- |
| Environment configuration | `docker compose up -d --force-recreate bot` |
| Application source or dependencies | `docker compose up -d --build bot` |

A standard container restart does not reload
modified environment variables from `.env`.

See Section 8.4 for container management procedures.

Do not start multiple bot instances using the
same Discord bot token.

#### Step 6: Verify Successful Recovery

```bash
docker compose ps
docker compose logs --tail 50 bot
```

Expected application connection messages:

```text
Discord bot connected successfully
Logged in as: <bot username>
```

Verify that the bot appears online on the
intended Discord server.

Submit the following command in an authorized channel:

```text
!ask help
```

The bot should return its built-in help response.

If the bot connects but does not respond,
continue with Section 11.2.

#### Local Python Deployment

For local development, activate the Python virtual
environment and verify installed dependencies:

```bash
python -m pip check
```

Start the application:

```bash
python bot.py
```

Review terminal output for connection errors.

Do not run the local Python application and
Docker deployment simultaneously using the
same Discord bot token.

#### Recovery Checklist

- [ ] Container status and logs reviewed.
- [ ] Discord token configuration verified.
- [ ] Message Content Intent enabled.
- [ ] Discord server installation verified.
- [ ] Required permissions verified.
- [ ] Internet and DNS connectivity verified.
- [ ] Ollama health status verified.
- [ ] Configuration changes applied.
- [ ] Successful Discord connection confirmed.
- [ ] Built-in help response verified.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

If the problem remains unresolved, record the
application version, deployment environment,
observed errors, and troubleshooting activities
before requesting additional support.

See Section 11.9 for additional troubleshooting
and support requirements.

### 11.2 Bot Is Online but Does Not Respond

#### Symptoms

- The Discord bot appears online but does not respond.
- Valid commands appear to be ignored.
- The bot responds in one channel but not another.
- The bot responds in test mode but not production mode.

#### Possible Causes

| Cause | Recommended Action |
| --- | --- |
| Incorrect command syntax | Verify the lowercase `!ask` command. |
| Message Content Intent disabled | Review Discord application settings. |
| Insufficient channel permissions | Review Discord roles and channel permissions. |
| Unauthorized production channel | Verify authorized channel IDs. |
| Empty authorized channel list | Configure approved channel IDs. |
| Message sent by another bot | Expected application behavior. |
| Configuration changes not applied | Recreate the bot container. |
| Unexpected application error | Review application logs. |

#### Step 1: Verify Command Syntax

The application requires the lowercase `!ask`
command followed by a space and a question.

| Test Message | Expected Result |
| --- | --- |
| `!ask help` | Built-in help response. |
| `!ask hello` | Built-in greeting response. |
| `!ask What is Python?` | Test mode or AI response. |
| `!ask` | Missing question warning. |
| `Hello` | No response. |
| `What is Python?` | No response. |
| `!ASK help` | No response. |
| `!askWhat is Python?` | No response. |

The command prefix is case-sensitive.

Submitting an empty command in an authorized
channel produces the following response:

```text
Please include a question after !ask.
```

Messages sent by the application itself or other
Discord bots are intentionally ignored.

Allow the configured request cooldown to expire
between applicable test messages.

#### Step 2: Verify Discord Configuration

Open the Discord Developer Portal:

https://discord.com/developers/applications

Select the correct application and verify that
Message Content Intent is enabled under the
Privileged Gateway Intents settings.

Verify the following channel permissions:

| Permission | Purpose |
| --- | --- |
| View Channel | Allows the bot to access the channel. |
| Send Messages | Allows the bot to respond. |

Review server roles, category permissions, and
channel-specific permission overrides.

If using Discord threads, verify the appropriate
thread permissions.

Do not grant Administrator permissions solely
to resolve channel permission problems.

See Section 4 for Discord configuration procedures.

#### Step 3: Verify Channel Authorization and Operating Mode

Review the private `.env` configuration:

```env
TEST_MODE=false
ALLOWED_CHANNEL_IDS=123456789012345678,987654321098765432
```

Replace the example channel IDs with actual
administrator-approved Discord channel IDs.

Multiple channel IDs must be separated by commas
and contain valid positive integer values.

| Operating Mode | Expected Behavior |
| --- | --- |
| `TEST_MODE=true` | Channel authorization is bypassed. Standard questions receive a predefined test response. |
| `TEST_MODE=false` | Channel authorization is enforced. Standard questions are processed through Ollama. |

Production requests from unauthorized channels
are intentionally ignored without a student-facing
warning.

An empty list of valid authorized channel IDs
prevents all production requests.

Built-in local responses remain available in both
operating modes, subject to applicable channel
authorization and cooldown restrictions.

If the bot responds in test mode but not production
mode, investigate channel authorization.

Use test mode only in a controlled testing environment
and restore production mode after testing.

See Sections 4.10, 6.4, and 9.5 for additional
configuration and testing procedures.

#### Step 4: Verify Request Restrictions

The default request cooldown is 10 seconds.

Submitting another applicable request during the
cooldown period produces a response similar to:

```text
Please wait 8.5 seconds before asking another question.
```

The displayed time depends on the remaining
cooldown period.

A cooldown response confirms that the application
is receiving and processing Discord commands.

| Observed Behavior | Recommended Action |
| --- | --- |
| Cooldown warning | Wait for the cooldown to expire. See Section 11.7. |
| AI busy response | Review concurrent request restrictions. See Section 11.8. |
| Local responses work but AI responses fail | Investigate Ollama connectivity and model availability. See Sections 11.4 and 11.5. |

#### Step 5: Review Application Logs

```bash
docker compose logs --tail 100 bot
docker compose logs -f bot
```

Monitor logs while submitting a valid command.

Press Ctrl+C to exit continuous log monitoring.

Review logs for permission errors, configuration
warnings, unexpected exceptions, and AI integration
errors.

Expected local response log message:

```text
Returning a local response
```

Expected accepted standard question log message:

```text
Received a student question
```

Unauthorized channel requests are recorded at
the DEBUG logging level and may not appear in
normal application logs.

The absence of these DEBUG messages does not
indicate a channel authorization failure.

#### Step 6: Apply Corrective Changes

| Change | Required Command |
| --- | --- |
| Environment configuration | `docker compose up -d --force-recreate bot` |
| Application source or dependencies | `docker compose up -d --build bot` |

Verify container status and startup logs:

```bash
docker compose ps
docker compose logs --tail 50 bot
```

See Section 8.4 for container management procedures.

#### Step 7: Verify Successful Recovery

Repeat the command tests in Step 1 using an
authorized Discord channel.

In production mode, verify that valid commands
submitted in unauthorized channels receive no
response.

Verify that messages sent by other Discord bots
are ignored.

#### Recovery Checklist

- [ ] Command syntax verified.
- [ ] Message Content Intent enabled.
- [ ] Discord channel permissions verified.
- [ ] Authorized channel IDs verified.
- [ ] Application operating mode verified.
- [ ] Request cooldown and concurrency reviewed.
- [ ] Application logs reviewed.
- [ ] Configuration changes applied.
- [ ] Built-in local responses verified.
- [ ] Standard question responses verified.
- [ ] Unauthorized channel restrictions verified.
- [ ] Other-bot message filtering verified.
- [ ] Original production configuration restored.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

If the problem remains unresolved, record the
command used, operating mode, observed behavior,
relevant logs, and troubleshooting activities.

See Section 11.9 for additional troubleshooting
and support requirements.

### 11.3 Bot Only Returns the Test Mode Response

#### Symptoms

Standard student questions receive the following response:

```text
Your question was received! Running in test mode.
```

Built-in local responses may continue to function normally.

#### Possible Causes

| Cause | Recommended Action |
| --- | --- |
| Test mode enabled | Review the private `.env` configuration. |
| TEST_MODE missing | Explicitly configure production mode. |
| Configuration changes not applied | Recreate the bot container. |
| Container using an earlier configuration | Verify the active environment variable. |
| Another application instance running | Verify that only one bot instance is active. |

#### Step 1: Verify Application Operating Mode

Review `TEST_MODE` in the private `.env` file.

| Configuration | Application Behavior |
| --- | --- |
| `TEST_MODE=true` | Enables test mode. |
| `TEST_MODE=false` | Enables production mode. |
| Missing variable | Defaults to test mode. |

The application compares the lowercase configuration
value with `true`. Other configured values, including
invalid or empty values, disable test mode.

Always explicitly configure either `true` or `false`.

In test mode:

- Standard questions receive a predefined response.
- Built-in local responses remain available.
- Standard questions are not submitted to Ollama.
- Channel authorization is bypassed.
- AI concurrency restrictions are bypassed.
- Request cooldown protection remains active.

See Section 6.4 for operating mode configuration.

#### Step 2: Verify Production Readiness

Before enabling production mode, verify that:

- The Discord bot connects successfully.
- Ollama is running and reports a healthy status.
- The required Helpbot model is available.
- Ollama connection settings are correct.
- Authorized Discord channels are configured.
- Required automated tests have passed.

Verify container status and installed models:

```bash
docker compose ps
docker compose exec project_ollama ollama list
```

Confirm that the custom `helpbot` model is available.

See Section 8.2 if model preparation is required.

#### Step 3: Configure Production Mode

For the default Docker deployment, configure the
following values in the private `.env` file:

```env
TEST_MODE=false
OLLAMA_HOST=http://project_ollama:11434/
OLLAMA_MODEL=helpbot
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
ALLOWED_CHANNEL_IDS=123456789012345678
```

Replace the example channel ID with the actual
administrator-approved channel ID or comma-separated
channel IDs.

For local Python development using Ollama on the
same host, use:

```env
OLLAMA_HOST=http://localhost:11434/
```

Do not use localhost to connect to the separate
Ollama container from inside the Discord bot container.

Save the private environment configuration.

See Sections 6.3 and 6.5 for configuration requirements.

#### Step 4: Apply Configuration Changes

Recreate the Discord bot container:

```bash
docker compose up -d --force-recreate bot
```

A standard container restart does not reload
modified environment variables from `.env`.

Rebuilding the application image is unnecessary
when only environment variable values change.

For local Python development, stop the existing
application process before restarting:

```bash
python bot.py
```

Existing host environment variables may override
values loaded from the private `.env` file.

Do not run multiple application instances using
the same Discord bot token.

See Section 8.4 for container management procedures.

#### Step 5: Verify the Active Configuration

Display only the active test mode environment variable:

```bash
docker compose exec bot python -c "import os; print(os.getenv('TEST_MODE', 'Not configured'))"
```

Expected output:

```text
false
```

If the output differs from the intended configuration,
review the private `.env` file and Docker Compose
environment settings.

Recreate the container after correcting the configuration.

Do not display the complete container environment
because it may contain confidential credentials.

#### Step 6: Verify Production Functionality

Allow the configured request cooldown to expire
between applicable test messages.

| Test | Expected Result |
| --- | --- |
| `!ask What is Python?` in an authorized channel | AI-generated educational response. |
| `!ask help` in an authorized channel | Built-in help response without contacting Ollama. |
| Valid command in an unauthorized channel | No response. |

Review application logs:

```bash
docker compose logs --tail 100 bot
docker compose logs --tail 100 project_ollama
```

Investigate connection failures, missing models,
request timeouts, and unexpected application errors.

#### Troubleshooting Reference

| Observed Problem | Recommended Action |
| --- | --- |
| Test mode response continues | Verify the active TEST_MODE value. |
| TEST_MODE is missing | Explicitly configure TEST_MODE=false. |
| Configuration changes have no effect | Recreate the bot container. |
| Bot stops responding in production mode | Verify authorized channel IDs. |
| Local responses work but AI responses fail | Verify Ollama connectivity and model availability. |
| Ollama connection failure | See Section 11.4. |
| Required AI model unavailable | See Section 11.5. |
| Unexpected or duplicate responses | Verify that only one bot instance is running. |

#### Temporary Return to Test Mode

If Ollama is unavailable, administrators may
temporarily enable test mode for controlled
diagnostic testing:

```env
TEST_MODE=true
```

Recreate the bot container to apply the change.

Test mode bypasses application-level channel
authorization and must not be used as an
unrestricted production fallback.

Restore `TEST_MODE=false` after resolving
the underlying issue.

#### Recovery Checklist

- [ ] Intended operating mode configured.
- [ ] Ollama health status verified.
- [ ] Required Helpbot model available.
- [ ] Ollama connection settings verified.
- [ ] Authorized Discord channels configured.
- [ ] Configuration changes applied.
- [ ] Active TEST_MODE value verified.
- [ ] AI-generated responses verified.
- [ ] Built-in local responses verified.
- [ ] Unauthorized channel restrictions verified.
- [ ] Only one bot instance running.
- [ ] Approved production configuration restored.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

Record configuration changes, observed behavior,
and troubleshooting results in the project
maintenance or development log.

See Section 11.9 for additional support requirements.

### 11.4 Ollama Connection Failure

#### Symptoms

The Discord bot connects successfully and returns
built-in local responses, but standard AI questions
fail to receive an AI-generated response.

Possible application responses include:

```text
Unable to connect to the AI server. Please try again later.
```

```text
The AI server took too long to respond. Please try again later.
```

Expected application log message prefixes:

```text
Ollama connection error:
Ollama request timed out:
```

#### Possible Causes

| Cause | Recommended Action |
| --- | --- |
| Ollama container stopped | Start the Ollama service. |
| Ollama container unhealthy | Review startup logs and host resources. |
| Incorrect Ollama hostname or port | Verify environment configuration. |
| Docker network configuration | Verify container network membership. |
| Network or firewall restrictions | Review network connectivity. |
| Insufficient hardware resources | Review CPU, memory, and GPU utilization. |
| AI request timeout | Investigate model loading and performance. |
| Configuration changes not applied | Recreate the Discord bot container. |

#### Step 1: Verify Ollama Container Status

```bash
docker compose ps -a
docker compose logs --tail 100 project_ollama
docker compose logs --tail 100 bot
```

Verify that the Ollama container is running
and reports a healthy status.

If the Ollama service is stopped, start it:

```bash
docker compose up -d project_ollama
```

Wait for Ollama to report a healthy status.

Review logs for startup failures, connection
errors, memory limitations, and unexpected
container restarts.

See Section 8.1 for Ollama startup requirements.

#### Step 2: Verify Ollama Availability

```bash
docker compose exec project_ollama ollama list
```

Confirm that Ollama responds successfully and
that the required `helpbot` model is available.

A successful model listing confirms that the
Ollama service is responding but does not verify
successful AI response generation.

If the required model is unavailable, continue
with Section 11.5.

#### Step 3: Verify Environment Configuration

For the default Docker deployment:

```env
OLLAMA_HOST=http://project_ollama:11434/
OLLAMA_MODEL=helpbot
```

For local Python development with Ollama running
directly on the same host:

```env
OLLAMA_HOST=http://localhost:11434/
OLLAMA_MODEL=helpbot
```

For an approved remote Ollama server, use the
address provided by the responsible administrator.

Do not use localhost inside the Discord bot
container to connect to a separate Ollama container.

Inside the Discord bot container, localhost
refers to the Discord bot container itself.

Verify the active container configuration:

```bash
docker compose exec bot python -c "import os; print(os.getenv('OLLAMA_HOST'))"
docker compose exec bot python -c "import os; print(os.getenv('OLLAMA_MODEL'))"
```

Expected output for the default Docker deployment:

```text
http://project_ollama:11434/
helpbot
```

Do not display the complete container environment
because it may contain confidential credentials.

See Section 6 for environment configuration requirements.

#### Step 4: Verify Docker Network Configuration

```bash
docker network ls
docker network inspect llm_project_net
```

Verify that both application containers are
connected to the `llm_project_net` network.

The default Compose configuration explicitly
names this network `llm_project_net` and uses
the bridge network driver.

The network is not configured with Docker's
`internal: true` setting.

Publishing the Ollama API port to the host is
not required for communication between the
application containers.

Do not expose the Ollama API publicly to resolve
a container networking problem.

#### Step 5: Test Ollama API Connectivity

From inside the running Discord bot container,
test the Ollama model listing API:

```bash
docker compose exec bot python -c "import os, httpx; r = httpx.get(os.environ['OLLAMA_HOST'].rstrip('/') + '/api/tags', timeout=10.0); r.raise_for_status(); print(r.status_code)"
```

Expected output:

```text
200
```

An HTTP status code of 200 confirms that the
Discord bot container can communicate with the
Ollama model listing API.

This diagnostic does not generate an AI response
or verify that the required model can run.

If the diagnostic fails, investigate the configured
hostname, port, Docker DNS resolution, network
membership, firewall restrictions, and Ollama
server availability.

The Discord bot container must be running before
this diagnostic can be executed.

#### Step 6: Investigate Request Timeouts

The application configures the Ollama HTTP client
with a timeout of 120 seconds.

This timeout is not necessarily a strict maximum
duration for the entire Discord request.

The API connectivity diagnostic in Step 5 uses
a separate timeout of 10 seconds.

Common causes of request timeouts include:

- Initial AI model loading.
- Insufficient system or GPU memory.
- CPU-based inference performance.
- Excessive concurrent AI requests.
- Large model context requirements.
- Heavy host system workload.
- Network communication problems.

Review resource utilization:

```bash
docker stats --no-stream
docker compose exec project_ollama ollama ps
```

For NVIDIA GPU deployments:

```bash
nvidia-smi
```

Investigate the underlying performance problem
before increasing the configured HTTP timeout.

See Sections 10.5 and 11.6 for resource monitoring
and AI performance troubleshooting.

#### Step 7: Apply Corrective Changes

| Change | Required Command |
| --- | --- |
| Corrected environment configuration | `docker compose up -d --force-recreate bot` |
| Ollama service requires a restart | `docker compose restart project_ollama` |

Coordinate service restarts with the responsible
administrator.

Restarting Ollama interrupts active AI requests
but does not remove persistent model data.

Wait for Ollama to report a healthy status
before submitting additional AI requests.

See Section 8.4 for container management procedures.

#### Step 8: Verify Successful Recovery

```bash
docker compose ps
docker compose exec project_ollama ollama list
```

Confirm that production mode is configured:

```env
TEST_MODE=false
```

Submit a standard question in an authorized
Discord channel:

```text
!ask What is Python?
```

Expected result: an educational AI-generated
response from the configured Ollama model.

Review application logs:

```bash
docker compose logs --tail 50 bot
```

Verify that no new connection errors or timeout
warnings occur during the recovery test.

If API connectivity succeeds but AI requests
continue to fail, investigate model availability
and Ollama API errors using Section 11.5.

#### Recovery Checklist

- [ ] Ollama container status and logs reviewed.
- [ ] Ollama health status verified.
- [ ] Required Helpbot model available.
- [ ] Ollama hostname and port verified.
- [ ] Active container configuration verified.
- [ ] Docker network membership verified.
- [ ] API connectivity diagnostic successful.
- [ ] Hardware resources reviewed.
- [ ] Configuration changes applied.
- [ ] Production AI response verified.
- [ ] Recovery logs reviewed.
- [ ] Troubleshooting results documented.

#### Troubleshooting Precautions

- Do not expose the Ollama API publicly.
- Do not delete persistent model storage.
- Do not disable firewall protections unnecessarily.
- Do not increase concurrency without reviewing resources.
- Do not expose confidential environment variables.
- Coordinate service restarts with the administrator.
- Record troubleshooting activities and observed results.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

If the problem remains unresolved, document the
container status, relevant error messages, Ollama
configuration, available system resources, and
troubleshooting activities.

See Section 11.9 for additional support requirements.

### 11.5 AI Model Not Found

#### Symptoms

The Discord bot connects successfully, and Ollama
is available, but standard AI questions fail
to produce an educational response.

If the configured model is unavailable, the
application may return:

```text
The AI server returned an error. Please try again later.
```

If the model configuration is empty, the
application returns:

```text
The AI model has not been configured yet.
```

#### Possible Causes

| Cause | Recommended Action |
| --- | --- |
| Required model not installed | Review installed models. |
| Incorrect model name or tag | Verify environment configuration. |
| Custom Helpbot model not created | Create the custom model. |
| Required base model unavailable | Download the Qwen base model. |
| Custom Modelfile unavailable | Verify repository and mount configuration. |
| Persistent model storage removed | Review Docker volume configuration. |
| Incorrect Ollama server | Verify the configured server address. |
| Configuration changes not applied | Recreate the Discord bot container. |

#### Step 1: Verify Ollama Status and Logs

```bash
docker compose ps
docker compose logs --tail 100 bot
docker compose logs --tail 100 project_ollama
```

Verify that Ollama is running and reports
a healthy status.

A healthy Ollama container does not guarantee
that the required model is installed.

Ollama API errors are recorded using the
following log message prefix:

```text
Ollama API error:
```

An empty model configuration generates:

```text
No Ollama model has been configured
```

An Ollama API error does not necessarily indicate
a missing model. Review the complete error details.

If Ollama is unavailable, continue with Section 11.4.

#### Step 2: Verify Model Configuration

Review the private `.env` file:

```env
OLLAMA_HOST=http://project_ollama:11434/
OLLAMA_MODEL=helpbot
```

| Model | Purpose |
| --- | --- |
| `qwen3.5:9b` | Required base AI model. |
| `helpbot` | Customized educational AI model. |

Verify the installed models:

```bash
docker compose exec project_ollama ollama list
```

The custom model may appear as `helpbot:latest`.

The configured model name must correspond to
an available model on the selected Ollama server.

#### Step 3: Prepare Missing Models

If the required base model is unavailable:

```bash
docker compose exec project_ollama ollama pull qwen3.5:9b
```

Model downloads require internet connectivity,
sufficient disk space, and access to the Ollama
model repository.

Verify that the custom Modelfile is accessible:

```bash
docker compose exec project_ollama ls -l /modelfiles/helpbot_modelfile.txt
```

| Location | Modelfile Path |
| --- | --- |
| Project repository | `modelfiles/helpbot_modelfile.txt` |
| Ollama container | `/modelfiles/helpbot_modelfile.txt` |

The Modelfile specifies the base model, educational
system prompt, response generation parameters,
and Discord formatting guidelines.

Verify that the Modelfile specifies:

```text
FROM qwen3.5:9b
```

Create or recreate the custom Helpbot model:

```bash
docker compose exec project_ollama ollama create helpbot -f /modelfiles/helpbot_modelfile.txt
```

Verify successful model creation:

```bash
docker compose exec project_ollama ollama list
docker compose exec project_ollama ollama show --modelfile helpbot
```

Downloading the base model alone does not create
the customized Helpbot model.

Modelfile changes require recreation of the
custom model before they affect AI responses.

See Section 8.2 for model preparation requirements.

#### Step 4: Test the Model Directly

Start an interactive Ollama session:

```bash
docker compose exec project_ollama ollama run helpbot
```

Submit a representative educational question:

```text
What is the difference between a Linux file and a directory?
```

Review the response for technical accuracy,
educational usefulness, appropriate length,
clear explanations, and formatting.

Exit the interactive session:

```text
/bye
```

A successful direct model test verifies basic
Ollama inference but does not independently
verify Discord integration.

AI-generated responses may vary between requests.

#### Step 5: Verify Active Bot Configuration

Display the model configured in the running
Discord bot container:

```bash
docker compose exec bot python -c "import os; print(os.getenv('OLLAMA_MODEL'))"
```

Expected output:

```text
helpbot
```

If the configured model name is incorrect,
correct the private `.env` file and recreate
the Discord bot container:

```bash
docker compose up -d --force-recreate bot
```

Recreating the bot container is normally
unnecessary when only a missing model has
been created and the existing configuration
is already correct.

See Section 8.4 for container management.

#### Step 6: Verify Discord Integration

Confirm that production mode is configured
and authorized Discord channel IDs are correct.

```env
TEST_MODE=false
```

Submit a standard question in an authorized
Discord channel:

```text
!ask What is Python?
```

Expected result: an educational AI-generated
response from the custom Helpbot model.

Review recent application logs:

```bash
docker compose logs --tail 50 bot
```

Verify that no new model-related errors occur
during the recovery test.

#### Persistent Model Storage

The Ollama service stores model data in the
Docker named volume defined as `ollama-data`.

The actual volume name may include the
Compose project name as a prefix.

Review available Docker volumes:

```bash
docker volume ls
```

If installed models disappear after container
recreation, investigate:

- Docker volume configuration.
- Changes to the Compose project name.
- Changes to the deployment directory.
- Accidental volume removal.
- Changes to the configured Ollama server.

Do not remove persistent volumes as a routine
model troubleshooting procedure.

See Sections 8.5 and 10.4 for persistent
storage and backup requirements.

#### Local Python Deployment

For local development using a separately
installed Ollama server, execute the applicable
commands directly on the Ollama host:

```bash
ollama list
ollama pull qwen3.5:9b
ollama create helpbot -f modelfiles/helpbot_modelfile.txt
ollama run helpbot
```

Execute the model creation command from the
project root or specify the appropriate
Modelfile path.

Verify that the local Python application
connects to the intended Ollama server.

#### Troubleshooting Reference

| Observed Problem | Recommended Action |
| --- | --- |
| Model download fails | Review internet connectivity and disk space. |
| Model creation fails | Review the Modelfile, base model, and Ollama logs. |
| Models disappear | Review persistent volume configuration. |
| Direct model testing succeeds but Discord requests fail | Review bot configuration and integration logs. |
| AI responses are slow | See Section 11.6. |
| Updated prompt behavior is missing | Recreate Helpbot using the updated Modelfile. |

#### Recovery Checklist

- [ ] Ollama health status verified.
- [ ] Application and Ollama logs reviewed.
- [ ] Correct Ollama server configured.
- [ ] Required base model available.
- [ ] Custom Modelfile accessible.
- [ ] Custom Helpbot model available.
- [ ] Installed model configuration verified.
- [ ] Direct model testing successful.
- [ ] Active bot model configuration verified.
- [ ] Configuration changes applied, if required.
- [ ] Production Discord AI response verified.
- [ ] Persistent model storage verified.
- [ ] Troubleshooting results documented.

#### Troubleshooting Precautions

- Do not delete existing models unnecessarily.
- Do not remove persistent Docker volumes.
- Do not substitute untested models in production.
- Do not expose the Ollama API publicly.
- Coordinate model changes with the administrator.
- Verify educational response quality after changes.
- Record model changes and troubleshooting results.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

If the problem remains unresolved, document the
configured model name, installed model list,
relevant errors, and troubleshooting activities.

See Section 11.9 for additional support requirements.

### 11.6 AI Responses Are Slow

#### Symptoms

- AI responses take longer than expected.
- Initial AI requests experience significant delays.
- Built-in local responses are faster than AI responses.
- Students frequently receive AI busy messages.
- AI requests occasionally time out.
- Host resource utilization increases during AI requests.

#### Possible Causes

| Cause | Recommended Action |
| --- | --- |
| Initial model loading | Compare initial and subsequent response times. |
| Insufficient CPU resources | Review host processing capacity. |
| Insufficient system memory | Review model size and context requirements. |
| Insufficient GPU memory | Review GPU resource utilization. |
| GPU acceleration unavailable | Verify NVIDIA and Docker GPU configuration. |
| Excessive concurrent requests | Review application concurrency limits. |
| Large model requirements | Evaluate model suitability for available hardware. |
| Large context configuration | Review model context length. |
| Network latency | Compare direct Ollama and Discord response times. |
| Excessive host workload | Review host and Docker resource availability. |

#### Step 1: Compare Local and AI Responses

Submit a built-in command in an authorized
Discord channel:

```text
!ask hello
```

The application should return its built-in
greeting without contacting Ollama.

Allow the configured cooldown to expire before
submitting a standard AI question:

```text
!ask What is Python?
```

Perform this comparison in production mode.

If local responses are significantly faster,
investigate Ollama inference performance and
available hardware resources.

Compare initial and subsequent AI response times.

The first request may take longer because
Ollama must load the model into memory.

Review currently loaded models:

```bash
docker compose exec project_ollama ollama ps
```

Models that are no longer loaded may require
additional loading time during subsequent requests.

#### Step 2: Review Hardware Resources

| Command | Purpose |
| --- | --- |
| `docker stats --no-stream` | Display current container resource usage. |
| `docker stats` | Continuously monitor container resources. |
| `docker compose exec project_ollama ollama ps` | Review loaded models and processor allocation. |

Review CPU utilization, memory usage, memory
limits, network activity, and block input/output.

Press Ctrl+C to exit continuous monitoring.

High CPU utilization during CPU-based inference
may be expected.

Sustained memory pressure, excessive swapping,
or repeated container failures may indicate
insufficient resources.

For Windows Docker Desktop deployments, also review:

- Available host CPU and memory.
- Docker storage capacity.
- WSL2 resource restrictions, if configured.
- GPU availability, if applicable.
- Other applications consuming system resources.

Avoid allocating excessive resources to Docker
at the expense of host operating system stability.

See Section 10.5 for additional monitoring procedures.

#### Step 3: Verify GPU Acceleration

For NVIDIA GPU-enabled deployments:

```bash
nvidia-smi
nvidia-smi -l 2
```

Press Ctrl+C to exit continuous monitoring.

Review Ollama processor allocation during or
shortly after an AI request:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml exec project_ollama ollama ps
```

Review the PROCESSOR column to determine whether
the loaded model uses CPU, GPU, or both.

If GPU acceleration is unavailable, verify:

- NVIDIA driver compatibility.
- Docker GPU support.
- GPU availability to the container.
- Optional GPU Compose configuration.
- Available GPU memory.

CPU-based inference remains supported but may
produce longer response times.

GPU acceleration is optional.

See Section 7 for GPU deployment requirements.

#### Step 4: Review AI Model Configuration

| Configuration | Current Value |
| --- | --- |
| Base model | `qwen3.5:9b` |
| Custom model | `helpbot` |
| Context length | 32768 tokens |
| Maximum generated tokens | 512 |
| Thinking mode | Disabled by the Python client |
| HTTP client timeout | 120 seconds |

The model context length is configured in
`modelfiles/helpbot_modelfile.txt`.

The maximum generated token setting is defined
in both the Modelfile and `ollama_client.py`.

The thinking mode and HTTP timeout settings
are configured in `ollama_client.py`.

Larger context lengths may increase memory
requirements. Longer generated responses may
increase inference time.

The maximum generated token setting may cause
lengthy explanations to end prematurely.

Evaluate the effect of configuration changes
on performance, memory usage, and educational
response quality.

Modelfile changes require recreating Helpbot.

Python client changes require rebuilding the
Discord bot container.

See Sections 8.2 and 10.2 for update procedures.

#### Step 5: Review Request Management

Recommended initial production settings:

```env
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

The cooldown limits repeated requests from
individual users.

The concurrency limit restricts the number of
active AI requests handled by the application.

Increasing concurrency may increase CPU usage,
system memory consumption, GPU utilization,
GPU memory consumption, response times, and
request timeout frequency.

If resource limitations occur, consider reducing
concurrency when configured above one.

Cooldown and concurrency restrictions do not
directly improve individual inference speed.

Apply environment configuration changes using
the container recreation procedure in Section 8.4.

See Sections 11.7 and 11.8 for request management
troubleshooting.

#### Step 6: Review Application Logs and Timeouts

```bash
docker compose logs --tail 100 bot
docker compose logs --tail 100 project_ollama
```

Review logs for:

- Request timeout warnings.
- Ollama connection errors.
- Model loading failures.
- Insufficient memory errors.
- GPU initialization failures.
- Unexpected application exceptions.
- Repeated container restarts.

An Ollama request timeout produces the following
student-facing response:

```text
The AI server took too long to respond. Please try again later.
```

The corresponding application log message begins:

```text
Ollama request timed out:
```

Investigate hardware limitations, model loading,
server workload, and network connectivity before
increasing the HTTP timeout.

Increasing the timeout does not improve
inference performance.

The configured 120-second HTTP timeout is not
necessarily a strict maximum duration for the
complete Discord request.

See Section 11.4 for connection troubleshooting.

#### Step 7: Test Ollama Performance Directly

During an approved maintenance or testing period:

```bash
docker compose exec project_ollama ollama run helpbot
```

Submit a representative educational question:

```text
Explain the difference between a Linux file and a directory.
```

Evaluate response time and educational quality.

Exit the interactive session:

```text
/bye
```

| Observed Behavior | Recommended Action |
| --- | --- |
| Direct Ollama responses are slow | Investigate model configuration and host resources. |
| Direct responses are significantly faster than Discord responses | Investigate application integration and network communication. |

Direct Ollama requests bypass the Discord bot's
cooldown and concurrency protections.

Avoid direct model testing during heavy
production usage.

#### Step 8: Establish a Performance Baseline

Use the performance monitoring record provided
in Section 10.5.

For AI performance troubleshooting, also record:

- Configured context length.
- Maximum generated tokens.
- Direct Ollama response time.
- Request timeout frequency.

Record representative measurements before and
after configuration changes.

Use comparable questions and testing conditions.

AI-generated response lengths and generation
times may vary between requests.

#### Troubleshooting Reference

| Observed Problem | Recommended Action |
| --- | --- |
| First request is slow | Evaluate initial model loading. |
| All AI responses are slow | Review hardware and model requirements. |
| High CPU utilization | Evaluate CPU inference or optional GPU acceleration. |
| High memory utilization | Review context length, model size, and concurrency. |
| GPU acceleration unavailable | Verify NVIDIA and Docker GPU configuration. |
| Frequent AI busy messages | Review workload and concurrency limits. |
| Frequent request timeouts | Investigate inference performance and connectivity. |
| Responses end unexpectedly | Review the maximum generated token setting. |
| Direct Ollama responses are slow | Investigate model and host performance. |
| Discord responses are slower than direct Ollama responses | Investigate integration and network latency. |
| Insufficient Docker Desktop resources | Review host and Docker resource configuration. |

#### Performance Troubleshooting Precautions

- Evaluate model requirements against available hardware.
- Change one performance setting at a time.
- Record measurements before and after changes.
- Avoid increasing concurrency without resource testing.
- Avoid increasing context length unnecessarily.
- Avoid replacing models without compatibility testing.
- Preserve educational response quality.
- Coordinate production configuration changes.
- Repeat applicable automated and live tests.
- Document changes and observed results.

#### Recovery Checklist

- [ ] Local and AI response times compared.
- [ ] Initial model loading evaluated.
- [ ] CPU and memory utilization reviewed.
- [ ] GPU acceleration verified, if applicable.
- [ ] Model configuration reviewed.
- [ ] Cooldown and concurrency settings reviewed.
- [ ] Docker Desktop resources reviewed, if applicable.
- [ ] Application and Ollama logs reviewed.
- [ ] Direct Ollama performance evaluated.
- [ ] Performance measurements documented.
- [ ] Applicable regression and live tests completed.

#### Performance Limitations

AI response times depend on hardware, model
configuration, question complexity, response
length, and server workload.

The application does not currently provide
streaming AI responses or a dedicated
performance monitoring dashboard.

No guaranteed AI response time has been
established for the final deployment environment.

Establish performance thresholds after testing
the application on the target hardware.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

Record performance issues, configuration changes,
and testing results in the project development
or maintenance log.

See Section 11.9 for additional support requirements.

### 11.7 Request Cooldown Messages

#### Symptoms

The Discord bot returns a message similar to:

```text
Please wait 8.5 seconds before asking another question.
```

The displayed time varies depending on the
remaining cooldown period.

This message represents intentional application
behavior rather than an application failure.

#### Purpose and Behavior

The request cooldown helps prevent excessive
requests, reduce server workload, promote fair
usage, and protect available system resources.

The application tracks cooldown periods separately
for individual Discord user IDs.

Cooldown protection applies to:

- Test mode requests.
- Production mode requests.
- Built-in local responses.

One user's cooldown does not prevent another
user from submitting a question, subject to
applicable channel and concurrency restrictions.

#### Step 1: Wait for the Cooldown Period

The default request cooldown is 10 seconds.

Wait for the indicated period to expire before
submitting another question.

Repeated requests during an active cooldown
period do not bypass the restriction.

#### Step 2: Verify Cooldown Configuration

Review the private `.env` file:

```env
REQUEST_COOLDOWN=10
```

The configured value represents the cooldown
period in seconds.

| Configuration | Expected Behavior |
| --- | --- |
| `REQUEST_COOLDOWN=10` | Default 10-second cooldown. |
| `REQUEST_COOLDOWN=5` | Five-second cooldown. |
| `REQUEST_COOLDOWN=2.5` | Two-and-a-half-second cooldown. |
| `REQUEST_COOLDOWN=0` | Cooldown protection disabled. |
| Negative value | Falls back to 10 seconds. |
| Invalid text value | Falls back to 10 seconds. |
| Infinite or NaN value | Falls back to 10 seconds. |
| Missing variable | Uses the default of 10 seconds. |

The application validates the configuration
during startup.

Valid cooldown values must be finite,
non-negative numbers.

Review application logs:

```bash
docker compose logs --tail 100 bot
```

Invalid configuration values generate the
following warning:

```text
Invalid REQUEST_COOLDOWN configuration. Using default cooldown of 10 seconds.
```

#### Step 3: Adjust and Apply Configuration

The recommended initial production configuration is:

```env
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

Administrators may adjust the cooldown according
to student demand and available system resources.

For example, increasing the cooldown:

```env
REQUEST_COOLDOWN=15
```

Decreasing the cooldown:

```env
REQUEST_COOLDOWN=5
```

Disabling cooldown protection is possible but
is not recommended for normal production operation.

Increasing the cooldown may reduce repeated
requests but does not directly improve individual
AI inference speed.

After modifying the private `.env` file,
recreate the Discord bot container:

```bash
docker compose up -d --force-recreate bot
```

For local Python deployment, restart the
application process.

A standard container restart does not reload
modified environment variables from `.env`.

See Section 8.4 for container management procedures.

#### Step 4: Verify Active Configuration

Display the configured cooldown environment variable:

```bash
docker compose exec bot python -c "import os; print(os.getenv('REQUEST_COOLDOWN', 'Not configured'))"
```

Expected output for the recommended configuration:

```text
10
```

This command displays the configured environment
variable rather than the validated runtime value.

Review application startup logs to identify
configuration validation warnings.

Invalid values cause the application to use
the default cooldown of 10 seconds.

#### Step 5: Verify Cooldown Functionality

Perform the following tests in an authorized
Discord channel.

| Test | Expected Result |
| --- | --- |
| Submit `!ask hello` after the cooldown expires. | Built-in greeting response. |
| Immediately submit `!ask help`. | Cooldown warning if the cooldown remains active. |
| Wait for the cooldown to expire and submit `!ask help`. | Built-in help response. |
| Have two different users submit local commands. | Each user's cooldown is tracked independently. |
| Submit repeated standard AI questions in production mode. | Applicable cooldown and concurrency restrictions are enforced. |

Allow sufficient time between test scenarios.

See Section 9.3 for detailed cooldown testing.

#### Cooldown and Concurrency Differences

| Protection | Purpose |
| --- | --- |
| Request cooldown | Limits how frequently an individual user can submit accepted requests. |
| Concurrent request limit | Limits how many AI requests the application processes simultaneously. |

An expired cooldown does not guarantee that
an AI processing slot is available.

Students may receive an AI busy response even
after their cooldown period has expired.

See Section 11.8 for concurrency troubleshooting.

#### Troubleshooting Reference

| Observed Problem | Recommended Action |
| --- | --- |
| Cooldown message appears | Wait for the indicated period. |
| Cooldown is too restrictive | Review the configured cooldown value. |
| Invalid cooldown configuration | Correct the value and recreate the container. |
| Cooldown remains at 10 seconds | Review configuration validation warnings. |
| Configuration changes have no effect | Recreate the bot container. |
| Cooldown protection is disabled | Verify whether REQUEST_COOLDOWN is zero. |
| Another user receives a cooldown warning | Review that user's individual request history. |
| AI busy message appears | See Section 11.8. |

#### Implementation and Limitations

The application uses Python's `time.monotonic()`
function to calculate elapsed cooldown time.

Cooldown records are maintained in memory
using individual Discord user IDs.

Consequently:

- Ordinary system clock adjustments do not
  affect cooldown calculations.
- Cooldown records are cleared when the
  application process restarts.
- Cooldown records are not stored in a database.
- Records are not shared between application
  instances.
- The cooldown dictionary may grow as additional
  users interact with the application.

The application is intended to operate as a
single Discord bot instance.

#### Troubleshooting Precautions

- Maintain cooldown protection in production.
- Avoid unnecessary application restarts.
- Coordinate configuration changes with the administrator.
- Evaluate student demand and available resources.
- Repeat applicable automated and live tests.
- Document configuration changes and observed results.

#### Recovery Checklist

- [ ] Expected cooldown behavior confirmed.
- [ ] Configured cooldown value verified.
- [ ] Configuration validation warnings reviewed.
- [ ] Configuration changes applied, if required.
- [ ] Active environment variable verified.
- [ ] Immediate repeated request restriction verified.
- [ ] Requests after cooldown expiration verified.
- [ ] Independent user cooldowns verified.
- [ ] Production AI request restrictions verified.
- [ ] Approved production configuration restored.
- [ ] Troubleshooting results documented.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

Record cooldown configuration changes,
troubleshooting activities, and testing results
in the project development or maintenance log.

See Section 11.9 for additional support requirements.

### 11.8 AI Busy Messages

#### Symptoms

When all available AI processing slots are occupied,
the application returns:

```text
The AI is currently busy. Please try again shortly.
```

When a student already has an active AI request,
the application returns:

```text
You already have an AI request in progress.
```

These messages represent intentional application
protections rather than application failures.

#### Purpose and Behavior

Concurrent request protection helps prevent
excessive AI workload, overlapping requests,
and unnecessary resource consumption.

The application enforces two restrictions:

| Restriction | Purpose |
| --- | --- |
| Global concurrent request limit | Limits the total number of active AI requests. |
| Individual active request limit | Prevents a user from having multiple active AI requests. |

Rejected requests are not automatically queued.

Students must submit their questions again
when an AI processing slot becomes available.

#### Step 1: Wait for Active Requests to Complete

The default concurrent request limit is one.

When an AI request is active, additional
standard AI requests are rejected until an
application processing slot becomes available.

Students with an existing active AI request
must wait for that request to complete.

Request cooldown restrictions also remain
applicable and are evaluated before AI
concurrency restrictions.

See Section 11.7 for cooldown troubleshooting.

#### Step 2: Verify Concurrent Request Configuration

Review the private `.env` file:

```env
MAX_CONCURRENT_REQUESTS=1
```

| Configuration | Expected Behavior |
| --- | --- |
| `MAX_CONCURRENT_REQUESTS=1` | One active AI request. |
| `MAX_CONCURRENT_REQUESTS=2` | Up to two active AI requests from different users. |
| Positive integer | Configured global concurrent request limit. |
| Zero or negative value | Falls back to one. |
| Decimal or invalid text | Falls back to one. |
| Missing variable | Uses the default limit of one. |

The application validates the concurrent
request configuration during startup.

Invalid values generate the following warning:

```text
Invalid MAX_CONCURRENT_REQUESTS configuration. Using default limit of 1.
```

Increasing the global concurrent request limit
does not allow an individual user to have
multiple active AI requests.

#### Step 3: Verify Operating Mode

| Application Behavior | Test Mode | Production Mode |
| --- | --- | --- |
| Request cooldown | Enforced | Enforced |
| Channel authorization | Bypassed | Enforced |
| Global AI concurrency protection | Bypassed | Enforced |
| Individual active AI request protection | Bypassed | Enforced |
| Built-in local responses | Available | Available |
| Ollama AI requests | Disabled | Enabled |

Built-in local responses do not require an
AI processing slot.

Local responses remain subject to applicable
channel authorization and cooldown restrictions.

Concurrency testing must be performed in
production mode within an approved testing
environment.

#### Step 4: Review Logs and Available Resources

```bash
docker compose logs --tail 100 bot
docker compose logs --tail 100 project_ollama
docker stats --no-stream
docker compose exec project_ollama ollama ps
```

Review logs for:

- Invalid concurrent request configuration.
- AI request timeout warnings.
- Ollama connection errors.
- Unexpected application exceptions.
- Container startup failures.
- AI server resource limitations.

For NVIDIA GPU deployments:

```bash
nvidia-smi
```

Frequent AI busy messages may indicate that
student demand exceeds the configured
concurrent request capacity.

Increasing concurrency may increase CPU usage,
system memory consumption, GPU utilization,
GPU memory consumption, response times, and
request timeout frequency.

See Sections 10.5 and 11.6 for resource
monitoring and performance troubleshooting.

#### Step 5: Adjust and Apply Configuration

The recommended initial production configuration is:

```env
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

Administrators may increase the concurrent
request limit after evaluating available
hardware resources and student demand.

For example:

```env
MAX_CONCURRENT_REQUESTS=2
```

This configuration permits up to two active
AI requests from different users.

Increasing application concurrency does not
guarantee that Ollama processes requests
in parallel.

Actual inference behavior depends on the
Ollama server configuration, model, and
available hardware.

After modifying the private `.env` file,
recreate the Discord bot container:

```bash
docker compose up -d --force-recreate bot
```

For local Python deployment, restart the
application process.

Coordinate application restarts with the
administrator and allow active requests to
complete when possible.

See Section 8.4 for container management.

#### Step 6: Verify Active Configuration

Display the configured concurrent request limit:

```bash
docker compose exec bot python -c "import os; print(os.getenv('MAX_CONCURRENT_REQUESTS', 'Not configured'))"
```

Expected output for the recommended configuration:

```text
1
```

This command displays the configured environment
variable rather than the validated runtime value.

Review application startup logs to identify
configuration validation warnings.

#### Step 7: Verify Concurrent Request Protection

Perform these tests in an approved testing
environment using production mode and authorized
Discord channels.

| Test | Expected Result |
| --- | --- |
| User A submits a standard AI question. | Request accepted and AI processing begins. |
| User B submits an AI question while User A's request is active and the limit is one. | Global AI busy response. |
| User A submits another AI question while their original request is active and their cooldown has expired. | Individual active request warning. |
| User B submits `!ask help` while User A's AI request is active. | Built-in help response, provided applicable restrictions are satisfied. |
| User B submits an AI question after User A's request completes. | Request accepted when a processing slot is available. |
| An active AI request encounters a controlled failure. | Processing slot released after error handling completes. |
| Two different users submit overlapping AI requests with the limit temporarily configured as two. | Both requests accepted when slots are available; additional AI requests rejected while both slots remain occupied. |

Allow applicable cooldown periods to expire
between test scenarios.

If an AI response completes before an overlapping
request can be submitted, repeat the test under
controlled conditions.

Only test increased concurrency when sufficient
hardware resources are available.

Restore the approved production configuration
after testing.

See Section 9.6 for detailed concurrent
request testing procedures.

#### Troubleshooting Reference

| Observed Problem | Recommended Action |
| --- | --- |
| Global AI busy message appears | Wait for an active request to complete. |
| Individual active request warning appears | Wait for the existing request to complete. |
| Cooldown message appears | See Section 11.7. |
| Frequent AI busy messages | Review student demand and available resources. |
| Invalid concurrency configuration | Configure a positive integer. |
| Configuration changes have no effect | Recreate the Discord bot container. |
| Local responses work while AI is busy | Expected application behavior. |
| AI requests remain slow | See Section 11.6. |
| AI requests repeatedly time out | Investigate Ollama performance and connectivity. |
| Processing slots remain unavailable | Review application logs and investigate request cleanup. |

#### Implementation and Limitations

The application tracks active AI requests using
an in-memory Python set containing Discord
user IDs.

Blocking Ollama requests execute through
`asyncio.to_thread()` to avoid blocking
Discord event processing.

A `finally` block releases active request
slots after request processing completes
or encounters an error.

Current implementation limitations include:

- Active request information is not persistent.
- Request tracking is not shared between
  separate application instances.
- Rejected requests are not automatically queued.
- Application restarts clear active request tracking.
- Direct Ollama requests bypass application
  concurrency restrictions.
- Cancelling an asynchronous request may release
  its application processing slot before the
  underlying worker thread finishes.

The application is intended to operate as
a single Discord bot instance.

#### Troubleshooting Precautions

- Maintain concurrency protection in production.
- Review resources before increasing limits.
- Avoid unnecessary application restarts.
- Coordinate changes with the administrator.
- Avoid direct Ollama testing during heavy usage.
- Repeat applicable automated and live tests.
- Restore approved production settings.
- Document configuration changes and results.

#### Recovery Checklist

- [ ] Expected AI busy behavior confirmed.
- [ ] Concurrent request configuration verified.
- [ ] Application operating mode verified.
- [ ] Configuration validation warnings reviewed.
- [ ] Available hardware resources reviewed.
- [ ] Configuration changes applied, if required.
- [ ] Active environment variable verified.
- [ ] Global concurrency restriction verified.
- [ ] Individual active request restriction verified.
- [ ] Built-in local responses verified.
- [ ] Processing slot recovery verified.
- [ ] AI failure recovery verified.
- [ ] Increased concurrency tested, if applicable.
- [ ] Approved production configuration restored.
- [ ] Troubleshooting results documented.

For NVIDIA GPU deployments, include both Compose
files in applicable Docker Compose commands.

Record concurrent request configuration changes,
performance observations, troubleshooting
activities, and testing results in the project
development or maintenance log.

See Section 11.9 for additional support requirements.

### 11.9 Additional Troubleshooting

#### General Troubleshooting

Use this section when an issue cannot be resolved
using Sections 11.1 through 11.8.

Begin with non-destructive diagnostic procedures
before modifying application configuration,
restarting services, or replacing components.

#### Step 1: Verify Docker Availability

```bash
docker --version
docker compose version
docker info
```

| Observed Problem | Recommended Action |
| --- | --- |
| Docker command unavailable | Verify Docker installation and PATH configuration. |
| Cannot connect to Docker daemon | Verify that Docker Engine or Docker Desktop is running. |
| Docker Compose unavailable | Verify Docker Compose installation. |
| Docker permission error | Review authorized Docker access. |
| Windows Docker startup failure | Review Docker Desktop and WSL2 configuration. |

For Windows deployments, verify WSL status:

```powershell
wsl --status
wsl --list --verbose
```

See Section 7 for Docker installation requirements.

#### Step 2: Validate Docker Configuration

For the default deployment:

```bash
docker compose config --quiet
```

For NVIDIA GPU deployments:

```bash
docker compose -f compose.yaml -f compose.gpu.yaml config --quiet
```

Successful validation should complete without
configuration errors.

Review the following files when validation fails:

- `compose.yaml`
- `compose.gpu.yaml`, if applicable
- `Dockerfile`
- `.dockerignore`
- `.env.example`
- Private `.env` configuration

Verify YAML indentation, required files,
environment configuration, and volume paths.

Use quiet configuration validation to avoid
displaying resolved confidential environment
variables.

Successful configuration validation does not
guarantee successful container startup.

#### Step 3: Review Container Status and Resources

```bash
docker compose ps -a
docker compose logs --tail 100 bot
docker compose logs --tail 100 project_ollama
docker stats --no-stream
docker system df
```

Review container status, startup failures,
health checks, application exceptions,
available resources, and storage utilization.

| Observed Problem | Reference |
| --- | --- |
| Discord connection failure | Section 11.1 |
| Bot online without responses | Section 11.2 |
| Unexpected test mode response | Section 11.3 |
| Ollama connection failure | Section 11.4 |
| Missing AI model | Section 11.5 |
| Slow AI responses | Section 11.6 |
| Request cooldown messages | Section 11.7 |
| AI busy messages | Section 11.8 |
| Hardware resource limitations | Section 10.5 |
| Suspected security incident | Section 10.6 |

See Section 8.4 for container management
and additional logging commands.

#### Step 4: Verify Environment Configuration

Compare the private `.env` file with the
project's `.env.example` template.

| Variable | Verification |
| --- | --- |
| `DISCORD_TOKEN` | Valid Discord bot token configured. |
| `TEST_MODE` | Intended operating mode configured. |
| `OLLAMA_HOST` | Correct Ollama server address configured. |
| `OLLAMA_MODEL` | Required AI model configured. |
| `REQUEST_COOLDOWN` | Valid finite, non-negative numeric value. |
| `MAX_CONCURRENT_REQUESTS` | Valid positive integer. |
| `ALLOWED_CHANNEL_IDS` | Approved Discord channel IDs configured. |

Verify that Git ignores the private environment file:

```bash
git check-ignore .env
git ls-files -- .env
```

The first command should identify `.env`.

The second command should produce no output.

Preserve existing credentials and configuration
when updating the private environment file.

Apply configuration changes using the container
recreation procedure in Section 8.4.

See Section 6 for environment configuration
and credential protection requirements.

#### Step 5: Review Recent Application Changes

```bash
git branch --show-current
git status --short
git rev-parse --short HEAD
git log -5 --oneline
git diff --stat
```

Determine whether the problem began after:

- Application source code changes.
- Python dependency updates.
- Environment configuration changes.
- Docker configuration or image updates.
- AI model or Modelfile changes.
- Host operating system updates.

Do not discard uncommitted changes or perform
a rollback without reviewing the changes and
coordinating with the administrator.

See Section 10.2 for application update
and rollback considerations.

#### Step 6: Run Automated Application Tests

Activate the project's Python virtual environment.

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Linux:

```bash
source .venv/bin/activate
```

Run dependency verification and automated tests:

```bash
python -m pip check
python test_bot.py
python -m unittest -v test_ollama_client
python -m py_compile bot.py ollama_client.py test_bot.py test_ollama_client.py
```

The final review automated testing baseline is:

| Test Category | Successful Checks |
| --- | ---: |
| Discord bot automated checks | 68 |
| Ollama client unit tests | 12 |
| Total | 80 |

Each verification command should complete
with an exit code of zero.

Some automated tests intentionally simulate
application failures and may generate warning
messages or error output.

Review the final test results and exit codes
before determining whether a test has failed.

Successful automated tests do not independently
verify Docker deployment, live Discord connectivity,
or actual AI inference.

See Section 9 for detailed testing procedures.

#### Step 7: Review Project Documentation

| Documentation | Purpose |
| --- | --- |
| `README.md` | Project overview, configuration, and quick-start instructions. |
| `docs/deployment-guide.md` | Deployment, maintenance, and troubleshooting. |
| `docs/development-log.md` | Development history, changes, and testing results. |
| `docs/uvdesk-knowledgebase.md` | Support and knowledgebase documentation. |
| `proposal.md` | Original project objectives and requirements. |
| `meeting-minutes/` | Project decisions and meeting records. |
| `.env.example` | Environment configuration template. |
| `requirements.txt` | Required Python dependencies. |
| `Dockerfile` | Discord bot container build configuration. |
| `compose.yaml` | Default Docker deployment configuration. |
| `compose.gpu.yaml` | Optional NVIDIA GPU configuration. |
| `modelfiles/helpbot_modelfile.txt` | Custom AI model configuration and educational prompt. |

Review documentation alongside the current
application version to identify configuration
or implementation differences.

See Section 10.7 for documentation maintenance.

#### Official Technical Resources

Additional technical information is available
through the following official documentation:

- [Python Documentation](https://docs.python.org/3/)
- [Discord Developer Documentation](https://discord.com/developers/docs/intro)
- [discord.py Documentation](https://discordpy.readthedocs.io/en/stable/)
- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Ollama Documentation](https://docs.ollama.com/)
- [HTTPX Documentation](https://www.python-httpx.org/)
- [Git Documentation](https://git-scm.com/doc)
- [Microsoft WSL Documentation](https://learn.microsoft.com/en-us/windows/wsl/)

Verify that external instructions are appropriate
for the installed software versions and
deployment environment.

Do not introduce unreviewed configuration
changes into a production deployment.

#### Step 8: Document and Escalate Unresolved Issues

Complete the following troubleshooting report
before requesting additional technical support.

##### Troubleshooting Report

| Information | Recorded Details |
| --- | --- |
| Date and time | |
| Reported by | |
| Application version or Git commit | |
| Operating system | |
| Python version | |
| Docker version | |
| Docker Compose version | |
| Deployment type | |
| AI model | |
| Operating mode | |
| Affected component | |
| Issue description | |
| Expected behavior | |
| Actual behavior | |
| Steps to reproduce | |
| Relevant error messages | |
| Recent application changes | |
| Container status | |
| Automated testing results | |
| Resource utilization | |
| Troubleshooting actions | |
| Corrective actions | |
| Resolution status | |
| Additional follow-up required | |

Include sufficient information for another
developer or administrator to reproduce
and investigate the problem.

If the issue remains unresolved:

1. Review the collected diagnostic information.
2. Remove confidential and sensitive information.
3. Consult the applicable project documentation.
4. Contact the responsible application maintainer
   or system administrator.
5. Provide the completed troubleshooting report.
6. Coordinate required corrective actions.
7. Repeat applicable application tests.
8. Document and communicate the final resolution.

Project-related issues may also be documented
through the project's GitHub repository when
appropriate and approved.

Security incidents must be handled using
the procedures described in Section 10.6.

#### Step 9: Verify Successful Resolution

Complete the applicable verification checks
after implementing corrective actions.

- [ ] Original issue reproduced or sufficiently identified.
- [ ] Underlying cause investigated.
- [ ] Corrective actions documented.
- [ ] Docker configuration validation passed.
- [ ] Required containers running.
- [ ] Ollama server availability verified.
- [ ] Required AI model available.
- [ ] Automated application tests passed.
- [ ] Discord connectivity verified.
- [ ] Production AI responses verified.
- [ ] Channel authorization verified.
- [ ] Request cooldown protection verified.
- [ ] Concurrent request protection verified.
- [ ] Approved production configuration restored.
- [ ] Relevant documentation updated.
- [ ] Resolution communicated to the administrator.

Only mark verification items as complete
after the corresponding checks have been
successfully performed.

Identify checks that are not applicable to
the selected deployment environment.

#### Troubleshooting Precautions

- Never expose confidential credentials.
- Never commit the private `.env` file.
- Never expose the Discord bot token.
- Never expose the Ollama API publicly as a troubleshooting shortcut.
- Avoid running duplicate Discord bot instances.
- Avoid unnecessary production service interruptions.
- Preserve persistent Ollama model storage.
- Back up important configuration before changes.
- Coordinate production changes with the administrator.
- Review application changes before deployment.
- Verify corrective actions through appropriate testing.
- Record troubleshooting activities and final results.

For NVIDIA GPU deployments, include both Compose
configuration files in applicable management commands.

See Section 10 for additional security,
backup, and maintenance requirements.

#### Final Deployment Considerations

The CPT Discord Help Bot is a student-developed
educational application designed to provide
AI-assisted support through Discord.

Successful deployment depends on appropriate
application configuration, available hardware,
Discord permissions, Ollama availability,
and administrative oversight.

Although AI inference is performed locally
through Ollama, Discord communication requires
internet connectivity.

AI-generated responses may contain inaccuracies
and should not replace instructor guidance
or official course materials.

The final Docker deployment, custom model behavior,
hardware performance, and live production safeguards
must be verified on the intended deployment
environment before production approval.

Maintain this deployment guide alongside the
application source code so that future developers
and administrators have accurate installation,
configuration, maintenance, and troubleshooting
instructions.