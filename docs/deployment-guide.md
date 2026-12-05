# CPT Discord Help Bot - Deployment Guide

## 1. Introduction

This guide provides instructions for installing, configuring, deploying, testing, and maintaining the CPT Discord Help Bot.

The bot allows students to submit questions through Discord and receive educational assistance from a locally hosted AI model using Ollama.

This guide is intended for instructors and system administrators responsible for deploying and maintaining the application.

## 2. Required Technologies

| Technology | Purpose |
|---|---|
| Python 3.13 | Runs the bot application |
| Git | Downloads and updates the project repository |
| Discord | Provides the student interaction interface |
| Discord Developer Portal | Registers and configures the bot |
| Discord.py | Handles Discord communication |
| Ollama | Hosts and runs the local AI model |
| Docker | Provides the container runtime for Ollama |
| Docker Compose | Configures and manages the Ollama container |
| Python-dotenv | Loads environment configuration variables |
| Python virtual environment | Isolates project dependencies |

## 3. System Requirements

- Windows or Linux operating system.
- Internet connectivity for Discord communication.
- Access to a Discord server with permission to install applications.
- Access to a running Ollama server.
- Sufficient memory and storage for the selected AI model.
- Python and Git installed.
- Docker and Docker Compose installed on the Ollama host when using containerized deployment.

The Discord bot and Ollama server may operate on the same computer or separate network-accessible systems.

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

The application uses the `ALLOWED_CHANNEL_IDS` environment variable to restrict AI requests to designated Discord channels.

Example single-channel configuration:

```
ALLOWED_CHANNEL_IDS=1234567890123456789
```

Example multiple-channel configuration:

```
ALLOWED_CHANNEL_IDS=1234567890123456789,9876543210987654321
```

Replace the example values with the actual Discord channel IDs.

When production mode is enabled, the bot silently ignores requests from unauthorized channels. If no valid channel IDs are configured, all channels are rejected.

Channel restrictions are bypassed when the application's `TEST_MODE` variable is set to `true`.

Restart the bot after changing the authorized channel configuration.

### 4.11 Generate a Discord Bot Token

The Discord bot token is required to authenticate the Python application with Discord.

1. Open the [Discord Developer Portal](https://discord.com/developers/applications).
2. Select the registered bot application.
3. Select Bot from the navigation menu.
4. Locate the Token section.
5. Click Reset Token.
6. Confirm the reset and complete authentication if prompted.
7. Copy the generated bot token.
8. Store the token securely for application configuration.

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

The Discord bot token must be treated as a confidential credential.

- Never commit the bot token to GitHub.
- Never include the token in documentation or screenshots.
- Never store the token directly in Python source code.
- Store the token in the private `.env` file.
- Verify that `.env` is excluded through `.gitignore`.
- Leave the token blank in `.env.example`.
- Restrict access to the environment configuration file.
- Reset the token immediately if it is exposed or compromised.

Resetting the bot token invalidates the previous token. After resetting the token, update the `.env` file and restart the application.

Each deployment should use its own Discord bot credentials rather than the credentials used during project development and testing.

## 5. Application Installation

### 5.1 Install Required Software

Before installing the application, verify that Python and Git are installed.

The application was developed and tested using Python 3.13.

Verify the installed software versions:

**Windows (PowerShell):**

```powershell
python --version
git --version
```

**Linux:**

```bash
python3 --version
git --version
```

If the required software is not installed, use the appropriate installation method for the operating system.

For Debian-based Linux systems:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip git
```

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

# Ollama configuration
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=

# Request cooldown in seconds
REQUEST_COOLDOWN=10

# Maximum number of simultaneous AI requests
MAX_CONCURRENT_REQUESTS=1

# Allowed Discord channel IDs (comma-separated)
ALLOWED_CHANNEL_IDS=
```

### 6.3 Environment Variable Reference

| Variable | Default | Description |
|---|---|---|
| `DISCORD_TOKEN` | None | Authentication token obtained from the Discord Developer Portal |
| `TEST_MODE` | `true` in template | Enables testing without contacting Ollama |
| `OLLAMA_HOST` | `http://localhost:11434` | Network address of the Ollama server |
| `OLLAMA_MODEL` | None | Name of the installed Ollama AI model |
| `REQUEST_COOLDOWN` | `10` | Minimum number of seconds between accepted requests from the same user |
| `MAX_CONCURRENT_REQUESTS` | `1` | Maximum number of simultaneous AI requests |
| `ALLOWED_CHANNEL_IDS` | None | Comma-separated list of authorized Discord channel IDs |

### 6.4 Testing Mode

For initial Discord connectivity testing, configure:

```env
TEST_MODE=true
```

Testing mode allows the bot to receive student questions and return a predefined response without contacting Ollama.

Channel restrictions and concurrent AI request protection are bypassed during testing mode. Request cooldowns remain active.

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

After verifying Discord connectivity and Ollama availability, configure:

```env
TEST_MODE=false
```

Before enabling production mode, verify that:

- A valid Discord bot token is configured.
- The Ollama server is running and accessible.
- The configured AI model is installed.
- At least one valid authorized Discord channel ID is configured.
- Request cooldown and concurrent request limits are appropriate for the deployment environment.

Restart the application after making configuration changes.

### 6.6 Protect the Environment File

The `.env` file contains confidential credentials and must not be committed to version control.

Verify that Git ignores the file:

```bash
git check-ignore .env
```

Expected output:

```text
.env
```

On Linux, restrict access to the environment file:

```bash
chmod 600 .env
```

The `.env.example` file should remain in the repository as a configuration template without confidential credentials.

## 7. Install Docker 

Documentation on installing Docker can be found here: https://docs.docker.com/engine/install/binaries/ 

## 8. Starting the Container

This section will provide instructions for installing, configuring, and running the Ollama AI server using Docker Compose.

Pull the project repository onto your host machine. Run the following commands while in the projects directory configure and deploy the container.

Validates configuration:

```bash
docker compose config
```

Alter the variables in the .env file to fit your needs. Pay attention to:

DISCORD_TOKEN: set so the bot has access to the channel.
OLLAMA_MODEL: set to the model you intend to use. This tells the Python program which model to call in it's requests.
TEST_MODE: set to false if you do not need to check the functionality of the script itself.

Once these are validated, you can build the container. Note that if you change anything in the .env or program, you must pull down the container, rebuild the 'bot' service, and put the container back up. 

Builds Python service for container:

```bash
docker compose build bot
```

Pull the Ollama image off of the internet:

```bash
docker compose pull
```

Run the container:
```bash
docker compose up
```

Now the bot and Ollama instances are running. To install a model of your choice in Ollama, run this:

```bash
docker compose exec project_ollama ollama pull <model of your choice>
```

Validate the installation with Ollama list:

```bash
docker compose exec project_ollama ollama list
```

This service will now run in the background as long as the system is running. The use the following command to disable the container:

```bash
docker compose down
```
### 8.2 Preparing Model

Install the model of your choice with:

```bash
docker compose exec project_ollama ollama pull <your model>
```
(by default the program is set up to use qwen3.5:9b

Alter the model file located in /modelfiles/helpbot_modelfile.txt. Change the FROM line found at the top:

```plaintext
FROM <your model>
```

Run this command to package the model and name it correctly:

```bash
docker compose exec project_ollama ollama create helpbot -f /modelfile/helpbot_modelfile.txt
```

## 9. Application Testing

### 9.1 Automated Testing

The project includes an automated test suite to verify application functionality without requiring a live Discord connection or running Ollama server.

Navigate to the project directory, activate the virtual environment, and run:

```bash
python test_bot.py
```

The automated test suite covers:

- Discord message handling.
- Command processing.
- Test mode responses.
- AI integration using simulated responses.
- Error handling.
- Empty AI responses.
- Long response handling.
- Markdown formatting.
- Typing indicators.
- Request cooldowns.
- Concurrent request protection.
- Environment configuration validation.
- Discord channel authorization.

As of December 1, 2026, the project contains 57 automated tests.

Verify that all tests pass and that the program returns an exit code of `0`.

**Windows (PowerShell):**

```powershell
$LASTEXITCODE
```

**Linux:**

```bash
echo $?
```

Some tests intentionally generate warning and error messages to verify application error handling.

### 9.2 Live Discord Connectivity Testing

1. Configure a valid Discord bot token.
2. Set `TEST_MODE=true` in the `.env` file.
3. Start the application using `python bot.py`.
4. Verify that the bot appears online in Discord.
5. Submit the following question in the designated channel:

```text
!ask What is Python?
```

Expected response:

```text
Your question was received! Running in test mode.
```

### 9.3 Request Cooldown Testing

With the default request cooldown configured to 10 seconds, submit two questions within 10 seconds of each other.

First question:

```text
!ask What is Linux?
```

Second question:

```text
!ask What is Python?
```

The first question should be accepted. The second question should receive a message indicating the remaining cooldown time.

After the cooldown expires, submit another question and verify that it is accepted.

### 9.4 Production AI Integration Testing

Before performing this test, verify that Ollama is running, the configured model is installed, and the authorized channel IDs are configured.

1. Stop the application.
2. Set `TEST_MODE=false` in the `.env` file.
3. Restart the application.
4. Submit a question in an authorized Discord channel.
5. Verify that the bot displays a typing indicator while processing the request.
6. Verify that the bot returns an educational AI-generated response.

### 9.5 Channel Restriction Testing

With production mode enabled:

1. Submit a question in an authorized channel.
2. Verify that the bot processes the question.
3. Submit a question in an unauthorized channel.
4. Verify that the bot silently ignores the request.

Unauthorized requests should not contact Ollama or trigger user cooldowns.

### 9.6 Concurrent Request Testing

Configure `MAX_CONCURRENT_REQUESTS=1` and restart the application in production mode.

1. Submit an AI request from one Discord account.
2. While the request is processing, submit another request from a different account.
3. Verify that the second user receives a message indicating that the AI is currently busy.
4. Wait for the first request to complete.
5. Verify that subsequent requests can be accepted.

### 9.7 Testing Status

| Test | Status |
|---|---|
| Automated test suite | 57 reported passing |
| Live Discord authentication | Passed |
| Live Discord connectivity | Passed |
| Live message handling | Passed |
| Live test mode response | Passed |
| Live request cooldown | Passed |
| Live Ollama integration | Pending |
| Live production channel restrictions | Pending |
| Live concurrent request protection | Pending |

Complete all pending integration tests before production deployment.


## 10. Security and Maintenance

### 10.1 Application Security

The following security practices should be followed when deploying and maintaining the application:

- Never expose Discord bot tokens or confidential credentials.
- Store confidential configuration values in the private `.env` file.
- Run the application using a non-root account.
- Grant only the Discord permissions required for operation.
- Restrict production bot access to authorized Discord channels.
- Maintain appropriate request cooldowns and concurrent request limits.
- Disable application testing mode before production deployment.
- Keep Python dependencies and supporting software updated.
- Restrict Ollama network access to authorized systems.
- Avoid exposing the Ollama API directly to the public internet.

### 10.2 Update the Application

Before updating the application, review the repository changes and securely back up the existing configuration.

Stop the running application or systemd service.

Navigate to the project directory and check for local changes:

```bash
git status
```

Download the latest application updates:

```bash
git pull --ff-only origin main
```

Activate the Python virtual environment and install any updated dependencies:

```bash
python -m pip install -r requirements.txt
```

Verify dependency compatibility:

```bash
python -m pip check
```

Run the automated test suite:

```bash
python test_bot.py
```

Review the test results before restarting the application.

### 10.3 Routine Maintenance

| Maintenance Task | Recommended Frequency |
|---|---|
| Review application logs | Weekly |
| Verify Discord bot availability | Daily |
| Review Python dependency updates | Monthly |
| Review operating system security updates | Weekly |
| Review Discord permissions | Monthly |
| Review authorized Discord channels | Monthly |
| Review Ollama model performance | Monthly |
| Run automated tests | After application changes |
| Back up configuration | Before application updates |
| Review deployment documentation | After configuration changes |

### 10.4 Configuration Backup

Maintain secure backups of the following deployment information:

- Private environment configuration file.
- Docker Compose configuration.
- Systemd service configuration.
- Installed AI model name and version.
- Deployment-specific configuration settings.

Backups containing confidential credentials must be protected from unauthorized access.

Application source code and documentation are maintained in the GitHub repository.

### 10.5 Resource Monitoring

Monitor the following system resources during application operation:

- CPU utilization.
- Memory utilization.
- GPU utilization, if applicable.
- Available disk space.
- AI response times.
- Concurrent AI requests.
- Application errors.
- Discord connectivity.

Adjust the request cooldown and concurrent request limits according to available system resources and student demand.

### 10.6 Security Incident Response

If a security incident or credential exposure occurs:

1. Stop the application if necessary.
2. Reset any compromised Discord bot tokens.
3. Review application logs.
4. Identify and correct the source of the exposure.
5. Update the private environment configuration.
6. Verify Discord permissions and authorized channels.
7. Run the automated test suite.
8. Restart the application after resolving the issue.
9. Document the incident and corrective actions.

### 10.7 Maintenance Documentation

Record significant application changes, configuration updates, resolved issues, and testing results in the project development log.

Update the deployment guide whenever installation procedures, dependencies, configuration requirements, or deployment methods change.

## 11. Troubleshooting

### 11.1 Discord Bot Fails to Connect

**Possible causes:**

- Missing or invalid Discord bot token.
- Incorrect `.env` configuration.
- Internet connectivity problems.
- Discord service availability issues.

**Resolution:**

- Verify that the `.env` file exists.
- Verify that `DISCORD_TOKEN` contains a valid token.
- Check network connectivity.
- Review application logs.
- Restart the application.

### 11.2 Bot Is Online but Does Not Respond

**Possible causes:**

- Message Content Intent is disabled.
- Incorrect Discord channel permissions.
- Incorrect command syntax.
- The channel is not authorized in production mode.

**Resolution:**

- Enable Message Content Intent in the Discord Developer Portal.
- Verify View Channels and Send Messages permissions.
- Verify that the question begins with `!ask`.
- Verify the `ALLOWED_CHANNEL_IDS` configuration.
- Restart the application after configuration changes.

### 11.3 Bot Only Returns the Test Mode Response

**Possible cause:**

The application is running with `TEST_MODE=true`.

**Resolution:**

After verifying Ollama availability and configuration, change the following setting:

```env
TEST_MODE=false
```

Restart the application.

### 11.4 Ollama Connection Failure

**Possible causes:**

- The Ollama server is not running.
- The Docker container is stopped.
- The configured Ollama host is incorrect.
- Network or firewall restrictions prevent communication.

**Resolution:**

- Verify that Ollama is running.
- Verify the `OLLAMA_HOST` configuration.
- Check network connectivity between the bot and Ollama.
- Review Docker and Ollama logs.

For containerized deployments, run the following commands from the directory containing the Docker Compose configuration:

```bash
docker compose ps
docker compose logs --tail=50
```

### 11.5 AI Model Not Found

**Possible causes:**

- The configured AI model is not installed.
- The model name or tag is incorrect.

**Resolution:**

- Verify the models installed on the Ollama server.
- Verify that `OLLAMA_MODEL` matches the installed model name and tag.
- Install the required model if necessary.
- Restart the Discord bot after changing its configuration.

### 11.6 AI Responses Are Slow

**Possible causes:**

- Insufficient CPU, GPU, or memory resources.
- Multiple simultaneous AI requests.
- Large AI model requirements.
- Network latency.
- Initial model loading.

**Resolution:**

- Monitor system resource utilization.
- Review Ollama logs.
- Reduce the concurrent request limit if necessary.
- Evaluate whether the selected model is appropriate for the available hardware.

### 11.7 Request Cooldown Messages

The application intentionally limits how frequently individual users can submit questions.

Wait for the indicated cooldown period before submitting another question.

Administrators can adjust the `REQUEST_COOLDOWN` environment variable if necessary.

### 11.8 AI Busy Messages

The application limits the number of simultaneous AI requests to protect server resources.

Wait for an active request to complete before submitting another question.

Administrators can adjust `MAX_CONCURRENT_REQUESTS` based on available server resources.

### 11.9 Additional Troubleshooting

If an issue cannot be resolved:

1. Review the application logs.
2. Review the environment configuration.
3. Run the automated test suite.
4. Review recent application changes.
5. Consult the project README and development log.
6. Document the issue and any corrective actions.

Never include confidential credentials in troubleshooting reports, screenshots, or GitHub issues.
```
