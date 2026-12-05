# CPT Discord Help Bot - UVDesk Knowledgebase Documentation

## 1. Introduction

This document provides instructions for establishing and maintaining a UVDesk knowledgebase for the CPT Discord Help Bot.

The knowledgebase provides students, instructors, and system administrators with a centralized source of information regarding application usage, configuration, troubleshooting, and support.

## 2. Purpose

The purpose of the knowledgebase is to:

- Provide students with instructions for using the Discord help bot.
- Answer frequently asked questions.
- Document common application errors and their solutions.
- Reduce repetitive technical support requests.
- Provide instructors with application configuration and maintenance information.
- Establish a consistent process for maintaining support documentation.

## 3. Intended Audience

| Audience | Purpose |
|---|---|
| Students | Learn how to use the bot and resolve common issues |
| Instructors | Configure, manage, and monitor the application |
| System Administrators | Deploy, maintain, and troubleshoot the application |
| Developers | Maintain application functionality and technical documentation |

## 4. Knowledgebase Scope

The knowledgebase contains support documentation covering
the following topics:

- Getting started with the CPT Discord Help Bot.
- Submitting questions using Discord.
- Understanding AI-generated responses and limitations.
- Educational guidance and responsible AI usage.
- Test mode and production mode.
- Request cooldowns and concurrent request limits.
- Authorized Discord channels.
- Discord bot permissions and configuration.
- Application installation and configuration.
- Docker deployment and container management.
- Ollama installation and custom AI model configuration.
- Automated testing and deployment validation.
- Common errors and troubleshooting.
- Credential protection and application security.
- Application updates and routine maintenance.
- Configuration backups and recovery.
- Resource monitoring and performance limitations.
- Reporting technical issues.

The knowledgebase supplements the existing project README,
deployment guide, development log, and project proposal.

The UVDesk knowledgebase is intended as a support documentation
resource and is not required for the Discord bot's runtime
operation.

Knowledgebase articles are maintained within the project
repository. Publication to a live UVDesk installation
remains subject to access, configuration, and approval.

Documented procedures should distinguish between verified
functionality, expected behavior, known limitations, and
pending deployment validation.

## 5. Knowledgebase Organization

The knowledgebase is organized into categories based on
article content, intended audience, and support requirements.

### 5.1 Knowledgebase Categories

| Category | Description |
|---|---|
| Getting Started | Introduction to the bot and instructions for accessing its features. |
| Student Support | Instructions for submitting questions, understanding AI responses, and resolving common usage issues. |
| Instructor Support | Application configuration, Discord permissions, authorized channels, and educational usage guidance. |
| Installation and Deployment | Application installation, Docker configuration, Ollama model setup, and deployment validation. |
| Troubleshooting | Common application errors, diagnostic procedures, and recommended solutions. |
| Security and Maintenance | Credential protection, application updates, backups, monitoring, and routine maintenance. |

### 5.2 Article Organization

Each knowledgebase article should include:

- A descriptive title.
- An appropriate knowledgebase category.
- An intended audience.
- A description of the topic or issue.
- Instructions or recommended solutions.
- Relevant examples or commands when applicable.
- Related documentation references when appropriate.

### 5.3 Article Access and Visibility

Student-facing articles should provide general usage
instructions and troubleshooting assistance.

Administrative articles should be restricted to authorized
instructors and system administrators where supported.

Confidential credentials, private configuration values,
and sensitive infrastructure information must not be
included in published articles.

### 5.4 Related Project Documentation

The knowledgebase supplements the following project
documentation:

- [Project README](../README.md)
- [Deployment Guide](deployment-guide.md)
- [Development Log](development-log.md)
- [Project Proposal](../proposal.md)

Repository-relative links should be converted to appropriate
accessible links when articles are published to UVDesk.

## 6. UVDesk Knowledgebase Setup

### 6.1 Prerequisites

Before configuring the knowledgebase, verify that the following requirements are met:

- Access to an operational UVDesk installation.
- An authorized administrative or knowledgebase management account.
- Permission to create and manage knowledgebase categories.
- Permission to create, edit, and publish support articles.
- Access to the CPT Discord Help Bot project documentation.

### 6.2 Access the UVDesk Administration Interface

1. Navigate to the organization's UVDesk installation.
2. Sign in using an authorized administrative account.
3. Locate the knowledgebase management section.
4. Verify that the account has the necessary permissions to manage categories and articles.

### 6.3 Create Knowledgebase Categories

Create the following categories using the knowledgebase management interface:

1. Getting Started
2. Student Support
3. Instructor Support
4. Installation and Deployment
5. Troubleshooting
6. Security and Maintenance

Add the appropriate category descriptions defined in Section 5.1.

### 6.4 Create Knowledgebase Articles

For each support article:

1. Navigate to the knowledgebase article management section.
2. Select the option to create a new article.
3. Enter a descriptive article title.
4. Assign the article to the appropriate category.
5. Identify the intended audience.
6. Enter the article content from the project documentation.
7. Add relevant search keywords or tags where supported.
8. Configure the appropriate visibility settings.
9. Save the article as a draft where supported.
10. Review the article for accuracy and formatting.
11. Verify that commands and documentation links are correct.
12. Remove confidential or sensitive information.
13. Obtain publication approval where required.
14. Publish the article after completing the review.
15. Verify the published article using an appropriate user account.

#### Article Publication Requirements

Before publishing an article, verify that:

- The article reflects the current application version.
- Configuration examples use placeholder values.
- Discord bot tokens and private credentials are not included.
- Administrative procedures have appropriate access restrictions.
- Verified functionality is distinguished from expected behavior.
- Pending deployment tests are clearly identified.
- Code examples and commands display correctly.
- Documentation links are accessible to the intended audience.
- The article does not expose sensitive infrastructure details.

Repository-relative documentation links must be converted
to accessible links before publication.

The repository should remain the primary source for
maintaining and updating project knowledgebase content.

Changes made to published articles should also be reflected
in the repository documentation to maintain consistency.

### 6.5 Configure Article Visibility

Student-facing articles should be available to students through the knowledgebase interface.

Administrative articles should be restricted to authorized instructors and system administrators where supported.

If the installed UVDesk version does not provide the required article-level access controls, maintain restricted administrative documentation in a separate access-controlled location.

### 6.6 Verify Knowledgebase Configuration

After creating the categories and articles, verify that:

- All required categories are available.
- Articles appear under the appropriate categories.
- Article formatting displays correctly.
- Search functionality returns relevant articles.
- Documentation links work correctly.
- Students can access the intended support articles.
- Restricted administrative information is protected.
- No confidential credentials are exposed.

### 6.7 Deployment Status

The knowledgebase content is maintained within the project's GitHub repository until access to the intended UVDesk installation is available.

The exact navigation options, category structure, and publication procedures may vary depending on the installed UVDesk version.

Final configuration and validation must be completed by an authorized administrator.

## 7. Student Support Articles

The following articles are intended for publication in the student-facing UVDesk knowledgebase.

### 7.1 Introduction to the CPT Discord Help Bot

**Category:** Getting Started

**Audience:** Students

The CPT Discord Help Bot provides educational assistance to students through Discord using a locally hosted artificial intelligence model.

The bot is designed to help students understand course concepts, troubleshoot technical problems, and develop problem-solving skills.

The bot supplements classroom instruction and does not replace instructor guidance.

### 7.2 Accessing the Discord Help Bot

**Category:** Getting Started

**Audience:** Students

To access the bot:

1. Sign in to Discord.
2. Navigate to the designated course Discord server.
3. Locate the authorized help bot channel.
4. Verify that the bot is online.
5. Submit a question using the `!ask` command.

Contact the instructor if the designated channel is unavailable.

### 7.3 Using the Ask Command

**Category:** Student Support

**Audience:** Students

The CPT Discord Help Bot uses the `!ask` command to
receive student questions.

#### Command Syntax

Enter `!ask` followed by a space and your question.

```text
!ask Your question here
```

#### Example Questions

```text
!ask What is a Python function?
```

```text
!ask How do Linux file permissions work?
```

```text
!ask What is the difference between a list and a tuple?
```

#### Command Requirements

- Use lowercase letters for the `!ask` command.
- Include a space between the command and the question.
- Submit questions in an authorized Discord channel
  when the bot is operating in production mode.
- Include sufficient information to explain your question.
- Wait for the current request to finish before submitting
  another AI request.
- Observe the configured request cooldown.

#### Common Command Mistakes

| Example | Expected Behavior |
|---|---|
| `!ask What is Python?` | Processes the question. |
| `!ASK What is Python?` | Command is ignored. |
| `!askWhat is Python?` | Command is ignored. |
| `!ask` | Requests that the student include a question. |
| `What is Python?` | Message is ignored. |
| `!ask help` | Displays built-in usage instructions. |

If a question is missing, the bot displays:

```text
Please include a question after !ask.
```

#### Asking Follow-up Questions

Each AI request is processed independently. The bot does
not maintain a conversation history between AI requests.

When asking a follow-up question, include any relevant
information from the previous question.

#### Test Mode

When the bot is operating in test mode, normal coursework
questions receive the following confirmation:

```text
Your question was received! Running in test mode.
```

This confirms that the bot received the question but does
not indicate that an AI-generated response was produced.

Built-in responses, such as greetings and help instructions,
remain available in test mode.

#### Related Articles

- Section 7.4 - Understanding AI-Generated Responses.
- Section 7.5 - Understanding Request Cooldowns.
- Section 7.6 - Understanding AI Busy Messages.
- Section 7.9 - Using Built-in Bot Responses.

### 7.4 Understanding AI-Generated Responses

**Category:** Student Support

**Audience:** Students

AI-generated responses are intended to provide educational
guidance, technical explanations, and troubleshooting
assistance to computer technology students.

#### Educational Guidance

The AI model is configured to:

- Explain technical concepts.
- Provide short code examples when appropriate.
- Offer hints and step-by-step guidance.
- Encourage independent problem-solving.
- Explain why suggested solutions work.
- Acknowledge uncertainty when appropriate.
- Warn students about potentially destructive commands.
- Focus on computer technology topics.

The bot is intended to supplement classroom instruction
rather than replace instructors or course materials.

#### AI Response Limitations

Students should understand that:

- AI-generated information may be inaccurate or incomplete.
- Responses may contain incorrect commands or code examples.
- Responses may be shortened by the configured output limit.
- Response times depend on available system resources.
- Each AI request is processed independently.
- Previous questions are not retained as conversation history.
- Off-topic questions may receive a short rejection.
- Educational and formatting guidelines may not always be
  followed correctly by the AI model.

#### Verifying AI Responses

Students should:

- Review responses carefully.
- Verify technical information using course materials.
- Consult official technical documentation when appropriate.
- Understand commands before executing them.
- Test suggested commands in authorized coursework environments.
- Ask follow-up questions when clarification is needed.
- Contact the instructor when information appears incorrect.

#### Security and Responsible Usage

Students must not submit confidential information, including:

- Passwords.
- API keys.
- Discord bot tokens.
- Private configuration values.
- Other sensitive credentials or personal information.

Although AI inference is performed through Ollama, questions
and responses are transmitted through Discord.

#### Response Formatting

The AI model is configured to use:

- Short paragraphs.
- Bullet points.
- Inline code formatting.
- Fenced code blocks.
- Concise technical explanations.

Markdown tables are discouraged because they may not
display correctly in Discord.

#### Related Articles

- Section 7.3 - Using the Ask Command.
- Section 7.7 - Academic Integrity and Appropriate Usage.
- Section 7.8 - Reporting Technical Issues.

### 7.5 Understanding Request Cooldowns

**Category:** Student Support

**Audience:** Students

The bot uses a per-user request cooldown to prevent
excessive requests and reduce unnecessary system usage.

#### How Request Cooldowns Work

- The default cooldown is 10 seconds.
- Authorized administrators may adjust the cooldown.
- Each student has an independent cooldown.
- One student's cooldown does not prevent another
  student from submitting a question.
- Cooldowns apply in both test mode and production mode.
- Built-in responses are also subject to the cooldown.

#### Cooldown Warning Message

If a question is submitted before the cooldown expires,
the bot displays a message similar to:

```text
Please wait 9.4 seconds before asking another question.
```

The displayed time represents the remaining cooldown
duration and may vary between requests.

#### What Students Should Do

1. Wait for the indicated cooldown duration.
2. Allow any existing AI request to finish.
3. Submit the question again using the `!ask` command.

Avoid repeatedly submitting the same question while
waiting for the cooldown to expire.

#### Cooldowns and AI Request Limits

The request cooldown is separate from the concurrent
AI request limit.

An expired cooldown does not guarantee that the AI
server is available to process another request.

Students may still receive an AI busy message if the
configured concurrent request limit has been reached.

#### Related Articles

- Section 7.3 - Using the Ask Command.
- Section 7.6 - Understanding AI Busy Messages.
- Section 7.9 - Using Built-in Bot Responses.

### 7.6 Understanding AI Busy Messages

**Category:** Student Support

**Audience:** Students

The bot limits simultaneous AI requests to protect server
resources and maintain application stability.

#### Concurrent AI Request Limits

- The default concurrent AI request limit is one.
- Authorized administrators may adjust this limit.
- The limit applies globally across students using the bot.
- Each student may have only one active AI request.
- Requests that exceed the limit are rejected rather than
  placed into a waiting queue.

#### AI Busy Message

If the AI server is processing the maximum number of
permitted requests, the bot responds:

```text
The AI is currently busy. Please try again shortly.
```

This indicates that the application's concurrent AI
request limit has been reached.

Students should wait briefly before submitting their
question again.

#### Existing AI Request Message

If a previous AI request from the same student is still
processing, the bot responds:

```text
You already have an AI request in progress.
```

Students should allow their existing request to finish
before submitting another question.

#### Understanding Request Restrictions

| Restriction | Purpose |
|---|---|
| Request cooldown | Limits how frequently a student may submit questions. |
| Concurrent request limit | Limits the total number of simultaneous AI requests. |
| Existing request protection | Prevents a student from submitting overlapping AI requests. |

These restrictions work together to reduce excessive
requests and protect available system resources.

#### Built-in Responses and Test Mode

Built-in responses, such as greetings and help instructions,
do not require an AI request slot.

Test mode does not submit questions to Ollama and does
not use the concurrent AI request limit.

Request cooldowns still apply to built-in responses
and test mode.

#### What Students Should Do

1. Allow existing AI requests to finish.
2. Wait for any applicable cooldown to expire.
3. Retry the question after a reasonable delay.
4. Avoid repeatedly submitting the same question.
5. Report persistent problems to the instructor or
   authorized support personnel.

#### Related Articles

- Section 7.3 - Using the Ask Command.
- Section 7.5 - Understanding Request Cooldowns.
- Section 7.8 - Reporting Technical Issues.
- Section 7.9 - Using Built-in Bot Responses.

### 7.7 Academic Integrity and Appropriate Usage

**Category:** Student Support

**Audience:** Students

The CPT Discord Help Bot is intended to support learning rather than complete coursework on behalf of students.

Students should:

- Use the bot to understand course concepts.
- Request explanations and troubleshooting guidance.
- Complete their own assignments.
- Follow instructor requirements regarding AI usage.
- Avoid submitting confidential or personal information.
- Communicate respectfully.
- Avoid excessive or disruptive requests.

Students are responsible for verifying AI-generated information and following the college's academic integrity policies.

### 7.8 Reporting Technical Issues

**Category:** Troubleshooting

**Audience:** Students

Students should report persistent technical issues to
the instructor or authorized support personnel.

#### Before Reporting an Issue

Verify the following:

- The Discord bot is online.
- The `!ask` command is entered correctly.
- The question is submitted in an authorized channel.
- The request cooldown has expired.
- Any previous AI request has finished.
- The question does not contain confidential information.

Review the relevant knowledgebase articles before
submitting a support request.

#### Required Information

When reporting a technical issue, provide:

- Date and approximate time of the issue, including time zone.
- Discord channel where the issue occurred.
- Description of the problem.
- Command or question submitted, excluding sensitive information.
- Expected behavior.
- Actual behavior.
- Error message received, if applicable.
- Whether the issue occurs consistently or intermittently.
- Steps already taken to resolve the issue.
- Relevant screenshots, if available.

#### Support Request Template

```text
Date and Time:
Time Zone:
Discord Channel:

Problem Description:

Command or Question:

Expected Behavior:

Actual Behavior:

Error Message:

Frequency of Issue:

Troubleshooting Steps Completed:

Additional Information:
```

#### Confidential Information

Never include the following in a support request:

- Passwords.
- Discord bot tokens.
- API keys.
- Authentication credentials.
- Private configuration values.
- Sensitive personal information.

Review screenshots and copied error messages before
submitting them to ensure confidential information
is not visible.

#### Reporting and Escalation

Report unresolved issues through the instructor's
designated support process.

Students should not attempt to modify the bot's
configuration, restart application containers, or
access administrative systems without authorization.

#### Related Articles

- Section 7.3 - Using the Ask Command.
- Section 7.5 - Understanding Request Cooldowns.
- Section 7.6 - Understanding AI Busy Messages.
- Section 9 - Troubleshooting Articles.

### 7.9 Using Built-in Bot Responses

**Category:** Student Support

**Audience:** Students

The CPT Discord Help Bot provides built-in responses to common
messages without requiring an AI-generated response.

#### Supported Commands

| Command | Expected Response |
|---|---|
| `!ask hi` | Greeting message |
| `!ask hello` | Greeting message |
| `!ask hey` | Greeting message |
| `!ask homie` | Greeting message |
| `!ask thanks` | Thank-you message |
| `!ask thank you` | Thank-you message |
| `!ask thx` | Thank-you message |
| `!ask help` | Bot usage instructions |

#### Example Greeting Response

```text
Hello! I'm the CPT Discord Help Bot. How can I help you with your coursework today?
```

#### Example Thank-You Response

```text
You're welcome! Happy to help.
```

#### Local Response Behavior

- Responses are generated directly by the bot.
- An Ollama connection is not required.
- Responses remain available when the AI is busy.
- Responses are available in test mode and production mode.
- Question text is case-insensitive for built-in responses.
- Trailing exclamation marks, question marks, and periods
  are supported.
- The `!ask` command itself must remain lowercase.
- Student request cooldowns remain active.
- Production channel restrictions remain active.
- Built-in responses do not consume an AI request slot.

#### Supported Formatting Examples

| Command | Expected Behavior |
|---|---|
| `!ask HELLO` | Greeting message |
| `!ask Hello!` | Greeting message |
| `!ask THANK YOU.` | Thank-you message |
| `!ask Help?` | Bot usage instructions |
| `!ASK hello` | Command is ignored |

#### Help Instructions

Students can use the following command to display usage
instructions and examples of supported questions:

```text
!ask help
```

The help response explains that the bot provides educational
guidance to help students learn rather than complete
assignments for them.

#### Normal Coursework Questions

Questions that do not match a built-in response continue
through the bot's standard question-processing system.

In test mode, these questions receive a test confirmation.

In production mode, eligible questions are submitted to
Ollama for an AI-generated response.

#### Related Articles

- Section 7.3 - Using the Ask Command.
- Section 7.4 - Understanding AI-Generated Responses.
- Section 7.5 - Understanding Request Cooldowns.
- Section 7.6 - Understanding AI Busy Messages.

## 8. Instructor Support Articles

The following articles are intended for instructors and authorized system administrators responsible for managing the CPT Discord Help Bot.

### 8.1 Configuring Discord Bot Permissions

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

The Discord bot requires appropriate permissions to receive
student questions and send responses.

#### Required Discord Permissions

| Permission | Requirement |
|---|---|
| View Channels | Required |
| Send Messages | Required |
| Read Message History | Optional |
| Send Messages in Threads | Required only when using threads |
| Administrator | Not required |

#### Discord Gateway Intents

Message Content Intent must be enabled through the
Discord Developer Portal.

This intent allows the application to access message
content and recognize the `!ask` command.

Message Content Intent is separate from Discord server
and channel permissions.

#### Channel Permissions

Verify that the bot has permission to:

- View authorized Discord channels.
- Receive student messages.
- Send responses in authorized channels.
- Send messages in threads when applicable.

Channel-specific permission overrides may affect the
bot's ability to respond.

Discord permissions and the application's authorized
channel configuration are separate access controls.

#### Security Recommendations

- Grant only the permissions necessary for operation.
- Do not grant Administrator permissions unnecessarily.
- Restrict access to administrative Discord channels.
- Protect the Discord bot token.
- Review permissions periodically.
- Review permissions after server or channel changes.
- Verify application behavior after configuration changes.

#### Permission Validation

Authorized administrators should verify that:

- The bot connects successfully to Discord.
- The bot receives valid `!ask` commands.
- The bot sends responses in authorized channels.
- Production requests from unauthorized channels are ignored.
- Thread permissions function correctly when threads are used.

#### Related Documentation

- Section 8.2 - Managing Authorized Discord Channels.
- Section 8.3 - Configuring Application Settings.
- Section 4 of the deployment guide - Discord Server Setup.
- Section 9 of the deployment guide - Application Testing.

### 8.2 Managing Authorized Discord Channels

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

The application restricts production-mode question
processing to designated Discord channels.

#### Configure Authorized Channels

To add or remove authorized channels:

1. Enable Developer Mode in Discord.
2. Obtain the channel IDs for the intended channels.
3. Open the private `.env` configuration file.
4. Update the `ALLOWED_CHANNEL_IDS` variable.
5. Save the configuration.
6. Apply the configuration changes.
7. Verify authorized and unauthorized channel behavior.

#### Example Configuration

Authorize a single Discord channel:

```env
ALLOWED_CHANNEL_IDS=1234567890123456789
```

Authorize multiple Discord channels:

```env
ALLOWED_CHANNEL_IDS=1234567890123456789,9876543210987654321
```

Replace the example values with actual Discord channel IDs.

#### Channel Configuration Validation

- Channel IDs must be positive integers.
- Multiple channel IDs must be separated by commas.
- Whitespace surrounding channel IDs is removed.
- Duplicate channel IDs are automatically eliminated.
- Empty entries are ignored.
- Invalid channel IDs are ignored and logged as warnings.

Invalid channel IDs may produce the following log message:

```text
Invalid Discord channel ID configuration: invalid_value
```

#### Apply Configuration Changes

For Docker deployments, recreate the bot container:

```bash
docker compose up -d --force-recreate bot
```

For local Python installations, stop and restart the
application using the updated environment configuration.

Restarting an existing Docker container without recreating
it does not apply updated environment variables.

#### Operating Mode Behavior

| Configuration | Expected Behavior |
|---|---|
| Test mode enabled | Application channel restrictions are bypassed. |
| Production mode with valid channel IDs | Questions are processed only in authorized channels. |
| Production mode with an empty channel list | Questions from all channels are ignored. |
| Production mode with only invalid channel IDs | Questions from all channels are ignored. |
| Production mode with valid and invalid channel IDs | Only valid configured channels are authorized. |

Unauthorized requests are silently ignored in production
mode.

Channel restrictions also apply to built-in responses
when production mode is enabled.

#### Configuration Validation

After applying configuration changes, verify that:

- [ ] The bot connects successfully to Discord.
- [ ] Questions in authorized channels receive responses.
- [ ] Questions in unauthorized channels are ignored.
- [ ] Built-in responses follow production channel restrictions.
- [ ] Multiple authorized channels function correctly.
- [ ] Invalid channel IDs generate appropriate warnings.
- [ ] An empty production channel configuration denies requests.
- [ ] Test mode behavior is understood.
- [ ] The intended production configuration is restored.

Perform configuration failure tests only in an isolated
or approved testing environment.

#### Security Recommendations

- Authorize only intended coursework channels.
- Review authorized channels periodically.
- Remove channel IDs that are no longer required.
- Protect the private `.env` configuration file.
- Do not rely on application channel restrictions in test mode.
- Maintain appropriate Discord server and channel permissions.

Discord permissions and application channel restrictions
are separate access controls.

#### Related Documentation

- Section 8.1 - Configuring Discord Bot Permissions.
- Section 8.3 - Configuring Application Settings.
- Section 4.10 of the deployment guide - Authorized channels.
- Section 6 of the deployment guide - Environment Configuration.
- Section 9.5 of the deployment guide - Channel Restriction Testing.

### 8.3 Configuring Application Settings

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

Application settings are managed through the private
`.env` configuration file.

The repository includes an `.env.example` template
containing the supported configuration variables.

#### Supported Configuration Variables

| Setting | Template Value | Purpose |
|---|---|---|
| `DISCORD_TOKEN` | Empty | Authenticates the application with Discord. |
| `TEST_MODE` | `true` | Controls test mode and production mode. |
| `OLLAMA_HOST` | `http://project_ollama:11434/` | Specifies the Ollama server address. |
| `OLLAMA_MODEL` | `helpbot` | Specifies the configured AI model. |
| `REQUEST_COOLDOWN` | `10` | Controls individual request frequency in seconds. |
| `MAX_CONCURRENT_REQUESTS` | `1` | Controls simultaneous AI requests. |
| `ALLOWED_CHANNEL_IDS` | Empty | Identifies authorized Discord channels. |

#### Example Docker Configuration

```env
DISCORD_TOKEN=YOUR_DISCORD_BOT_TOKEN
TEST_MODE=true
OLLAMA_HOST=http://project_ollama:11434/
OLLAMA_MODEL=helpbot
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
ALLOWED_CHANNEL_IDS=
```

Replace placeholder values with the appropriate private
configuration values before starting the application.

#### Configuration Validation

| Setting | Validation Behavior |
|---|---|
| `DISCORD_TOKEN` | A missing or whitespace-only token prevents application startup. |
| `TEST_MODE` | Defaults to true when missing. Only the value true, ignoring capitalization, enables test mode. |
| `OLLAMA_HOST` | Must identify a reachable Ollama server. |
| `OLLAMA_MODEL` | Must identify an available AI model. |
| `REQUEST_COOLDOWN` | Must be a finite, non-negative number. Invalid values fall back to 10 seconds. |
| `MAX_CONCURRENT_REQUESTS` | Must be a positive integer. Invalid values fall back to one. |
| `ALLOWED_CHANNEL_IDS` | Invalid channel IDs are ignored and logged as warnings. |

Setting `REQUEST_COOLDOWN` to zero disables the
request cooldown.

An empty authorized channel list prevents all channel
requests from being processed in production mode.

Invalid or empty `TEST_MODE` values are interpreted
as false. Administrators should explicitly configure
this setting as either true or false.

#### Docker and Local Configuration

For Docker deployments, use the Ollama service hostname:

```env
OLLAMA_HOST=http://project_ollama:11434/
```

For local Python installations using an Ollama server
running on the same computer, use:

```env
OLLAMA_HOST=http://localhost:11434/
```

For an approved remote Ollama server, configure the
appropriate server address.

The configured model must be available on the selected
Ollama server.

#### Applying Configuration Changes

For Docker deployments, recreate the bot container:

```bash
docker compose up -d --force-recreate bot
```

Review application logs:

```bash
docker compose logs --tail 100 bot
```

For local Python installations, stop and restart the
application using the updated configuration.

Existing operating system environment variables may
take precedence over values loaded from `.env` during
local Python execution.

Do not start multiple instances of the bot using the
same Discord bot token.

#### Configuration Security

- Never commit the private `.env` file to Git.
- Use placeholder values in documentation.
- Restrict access to the configuration file.
- Maintain a secure backup of required configuration.
- Never publish Discord bot tokens.
- Rotate exposed credentials when necessary.
- Review configuration changes before deployment.
- Avoid displaying private configuration in screenshots
  or support requests.

Verify that Git ignores the private configuration file:

```bash
git check-ignore .env
```

Verify that the private configuration file is not tracked:

```bash
git ls-files -- .env
```

The first command should identify `.env` as ignored.

The second command should return no output.

#### Configuration Validation Checklist

- [ ] Discord bot token is configured.
- [ ] Intended operating mode is configured.
- [ ] Ollama server address is correct.
- [ ] Required AI model is available.
- [ ] Request cooldown is valid.
- [ ] Concurrent request limit is valid.
- [ ] Authorized Discord channels are configured for production.
- [ ] Private configuration is protected.
- [ ] Configuration changes have been applied.
- [ ] Application logs have been reviewed.
- [ ] Expected application behavior has been verified.

#### Related Documentation

- Section 8.2 - Managing Authorized Discord Channels.
- Section 8.4 - Managing AI Request Limits.
- Section 8.5 - Managing Testing and Production Modes.
- Section 6 of the deployment guide - Environment Configuration.
- Section 8 of the deployment guide - Starting the Container.
- Section 10 of the deployment guide - Security and Maintenance.

### 8.4 Managing AI Request Limits

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

The application includes request management features to
protect AI server resources, prevent excessive requests,
and maintain application stability.

#### Default Configuration

The following settings are configured in the private
`.env` file:

```env
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

#### Request Management Settings

| Setting | Default | Valid Values |
|---|---|---|
| `REQUEST_COOLDOWN` | 10 seconds | Finite, non-negative numbers |
| `MAX_CONCURRENT_REQUESTS` | 1 | Positive integers |

The request cooldown controls how frequently individual
students can submit accepted questions.

The concurrent request limit controls how many AI
requests can be processed simultaneously.

Each student may have only one active AI request,
regardless of the configured concurrent request limit.

#### Configuration Validation

Invalid cooldown values fall back to the default
duration of 10 seconds.

The application logs the following warning:

```text
Invalid REQUEST_COOLDOWN configuration. Using default cooldown of 10 seconds.
```

Invalid concurrent request limits fall back to the
default limit of one.

The application logs the following warning:

```text
Invalid MAX_CONCURRENT_REQUESTS configuration. Using default limit of 1.
```

Setting `REQUEST_COOLDOWN` to zero disables the
request cooldown.

Setting `MAX_CONCURRENT_REQUESTS` to zero is invalid
and causes the application to use its default limit.

#### Request Management Behavior

| Feature | Test Mode | Production Mode |
|---|---|---|
| Request cooldown | Active | Active |
| Concurrent AI request limit | Bypassed | Active for AI requests |
| Overlapping AI request protection | Bypassed | Active for AI requests |
| Built-in responses | Available | Available in authorized channels |

Built-in responses do not consume AI request slots
but remain subject to request cooldowns.

Requests exceeding the concurrent AI request limit
are rejected rather than placed into a waiting queue.

#### Evaluating Server Resources

Instructors and administrators should evaluate server
performance before increasing request limits.

Consider the following factors:

- Number of students using the application.
- Available CPU resources.
- Available GPU resources and video memory.
- Available system memory.
- AI model response times.
- Frequency of AI busy messages.
- Frequency of request timeouts.
- Overall application stability.

The default concurrent request limit of one provides
a conservative starting configuration.

Increasing the limit may increase resource consumption
and response times.

#### Applying Configuration Changes

1. Record the existing configuration values.
2. Update the required settings in `.env`.
3. Save the configuration file.
4. Apply the configuration changes.
5. Review application logs.
6. Verify application behavior.
7. Restore previous values if stability decreases.

For Docker deployments, recreate the bot container:

```bash
docker compose up -d --force-recreate bot
```

Review application logs:

```bash
docker compose logs --tail 100 bot
```

Monitor container resource usage:

```bash
docker compose stats --no-stream
```

For local Python installations, stop and restart
the application using the updated configuration.

#### Request Limit Validation

- [ ] Default cooldown functions correctly.
- [ ] Individual student cooldowns remain independent.
- [ ] Invalid configuration values use the defaults.
- [ ] A zero-second cooldown disables cooldown protection.
- [ ] Concurrent AI request limits are enforced.
- [ ] Overlapping AI requests from the same student are rejected.
- [ ] Built-in responses remain available while the AI is busy.
- [ ] AI request slots are released after completion or failure.
- [ ] Resource usage remains acceptable.
- [ ] The intended production configuration is restored.

Perform configuration failure and concurrency tests
only in an isolated or approved testing environment.

#### Known Limitations

The application does not currently provide a waiting
queue for AI requests.

Request limits do not guarantee a specific response
time or number of supported students.

Performance depends on the selected AI model,
available hardware, and workload.

Final production performance and concurrency testing
remain pending.

#### Related Documentation

- Section 7.5 - Understanding Request Cooldowns.
- Section 7.6 - Understanding AI Busy Messages.
- Section 8.3 - Configuring Application Settings.
- Section 9.3 of the deployment guide - Request Cooldown Testing.
- Section 9.6 of the deployment guide - Concurrent Request Testing.
- Section 10.5 of the deployment guide - Resource Monitoring.

### 8.5 Managing Testing and Production Modes

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

The application supports two operating modes that allow
administrators to verify Discord functionality independently
of the Ollama AI server.

#### Test Mode

Enable test mode in the private `.env` file:

```env
TEST_MODE=true
```

Test mode allows administrators to verify Discord
communication without requiring a functioning Ollama server.

Normal coursework questions receive the following response:

```text
Your question was received! Running in test mode.
```

Built-in responses remain available without contacting
the AI server.

Test mode should be used for initial configuration,
connectivity testing, and troubleshooting.

#### Production Mode

Enable production mode:

```env
TEST_MODE=false
```

Production mode submits eligible coursework questions
to Ollama for AI-generated responses.

Production mode requires:

- A valid Discord bot token.
- Appropriate Discord permissions.
- A functioning Ollama server.
- An installed and configured AI model.
- Valid authorized Discord channel IDs.
- Sufficient server resources.

#### Operating Mode Comparison

| Feature | Test Mode | Production Mode |
|---|---|---|
| Discord connectivity | Required | Required |
| Ollama connectivity for AI responses | Not required | Required |
| AI-generated responses | Disabled | Enabled |
| Built-in responses | Available | Available |
| Request cooldown | Active | Active |
| Authorized channel restrictions | Bypassed | Enforced |
| Concurrent AI request limits | Bypassed | Enforced for AI requests |
| Overlapping AI request protection | Bypassed | Enforced for AI requests |

Discord server and channel permissions remain applicable
in both operating modes.

#### Configuration Behavior

The application defaults to test mode when `TEST_MODE`
is not configured.

The value `true` enables test mode regardless of
capitalization.

Other values, including invalid or empty values, are
interpreted as false.

Administrators should explicitly configure the intended
operating mode using either `true` or `false`.

#### Applying Operating Mode Changes

1. Open the private `.env` configuration file.
2. Update the `TEST_MODE` setting.
3. Save the configuration file.
4. Apply the configuration changes.
5. Review application logs.
6. Verify the intended operating mode.

For Docker deployments, recreate the bot container:

```bash
docker compose up -d --force-recreate bot
```

Review application logs:

```bash
docker compose logs --tail 100 bot
```

For local Python installations, stop and restart
the application using the updated configuration.

Restarting an existing Docker container without
recreating it does not apply updated environment variables.

#### Production Readiness Checklist

Before enabling production mode, verify that:

- [ ] Discord connectivity has been tested successfully.
- [ ] Required Discord permissions are configured.
- [ ] The private configuration file is protected.
- [ ] Ollama is running and reachable.
- [ ] The required AI model has been created.
- [ ] Authorized Discord channel IDs are configured.
- [ ] Request cooldown settings are valid.
- [ ] Concurrent request limits are valid.
- [ ] Automated application tests have passed.
- [ ] Required deployment approval has been obtained.

For Docker deployments, verify available AI models:

```bash
docker compose exec project_ollama ollama list
```

The configured custom model should appear in the list.

#### Production Mode Validation

After enabling production mode, verify that:

- [ ] Normal coursework questions receive AI responses.
- [ ] Built-in responses continue to function.
- [ ] Unauthorized channel requests are ignored.
- [ ] Request cooldowns function correctly.
- [ ] Concurrent AI request limits are enforced.
- [ ] AI connection failures are handled appropriately.
- [ ] Application logs do not indicate unexpected errors.
- [ ] Resource usage remains acceptable.

Perform failure and concurrency tests only in an
isolated or approved testing environment.

#### Returning to Test Mode

Administrators may temporarily return the application
to test mode when troubleshooting Discord connectivity
or AI server problems.

Test mode bypasses application channel restrictions
and concurrent AI request protection.

Do not leave test mode enabled unintentionally in
a production environment.

Restore the intended operating mode after troubleshooting
and verify the application configuration.

#### Related Documentation

- Section 8.2 - Managing Authorized Discord Channels.
- Section 8.3 - Configuring Application Settings.
- Section 8.4 - Managing AI Request Limits.
- Section 6.4 of the deployment guide - Testing Mode.
- Section 6.5 of the deployment guide - Production Mode.
- Section 8 of the deployment guide - Starting the Container.
- Section 9 of the deployment guide - Application Testing.

### 8.6 Monitoring Application Operation

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

Instructors and authorized administrators should periodically
monitor application operation to maintain availability,
security, and educational effectiveness.

#### Routine Operational Checks

Verify that:

- The Discord bot is online.
- Student questions are being processed.
- AI responses are educational and relevant.
- Built-in responses function correctly.
- Request cooldowns are functioning.
- Concurrent request limits are functioning.
- Unauthorized channels are restricted in production mode.
- Application logs do not contain unresolved errors.
- AI server resources remain within acceptable operating limits.

#### Docker Container Monitoring

Display the current container status:

```bash
docker compose ps
```

Display all containers associated with the project,
including stopped containers:

```bash
docker compose ps -a
```

Both application services should be running during
normal Docker deployment.

The Ollama service should report a healthy status.

A healthy Ollama container does not guarantee that
the required AI model is installed or functioning correctly.

#### Application Log Monitoring

Display recent Discord bot logs:

```bash
docker compose logs --tail 100 bot
```

Display recent Ollama server logs:

```bash
docker compose logs --tail 100 project_ollama
```

Monitor Discord bot logs continuously:

```bash
docker compose logs -f bot
```

Press Ctrl+C to stop following the logs.

Stopping the log display does not stop the application.

#### Log Review Guidelines

| Log Information | Recommended Action |
|---|---|
| Successful Discord connection | Confirm normal application operation. |
| Authentication errors | Verify the Discord bot configuration. |
| Invalid configuration warnings | Review the affected environment settings. |
| Ollama connection errors | Verify AI server availability. |
| AI request timeouts | Investigate server workload and performance. |
| Model availability errors | Verify the configured AI model. |
| Unexpected application errors | Record the issue and investigate its cause. |

Do not publish logs containing confidential information
without removing sensitive details.

#### Ollama Model Monitoring

Display installed AI models:

```bash
docker compose exec project_ollama ollama list
```

The configured custom model, `helpbot`, should appear
in the list when the recommended configuration is used.

Display currently loaded AI models:

```bash
docker compose exec project_ollama ollama ps
```

A model may not appear in the loaded model list when
it is idle or has been unloaded from memory.

#### Resource Monitoring

Display current container resource usage:

```bash
docker compose stats --no-stream
```

Administrators should monitor:

- CPU utilization.
- System memory consumption.
- GPU utilization when applicable.
- Available GPU memory when applicable.
- Available disk space.
- AI response times.
- Frequency of request timeouts.
- Frequency of AI busy messages.
- Container restarts and unexpected failures.

For NVIDIA GPU deployments, administrators may also
use the following command on a supported host:

```bash
nvidia-smi
```

Use both Compose configuration files consistently
when managing an optional GPU deployment.

#### Recommended Monitoring Schedule

| Frequency | Recommended Activities |
|---|---|
| Daily during active use | Verify bot availability and review significant errors. |
| Weekly | Review application logs, resource usage, and AI response quality. |
| Monthly | Review configuration, permissions, dependencies, and recurring issues. |
| After application updates | Verify connectivity, AI responses, request limits, and channel restrictions. |
| After an incident | Verify recovery and document corrective actions. |

#### Monitoring Limitations

The application does not currently include:

- An automated monitoring dashboard.
- Automated administrator notifications.
- Historical performance reporting.
- Automated security incident detection.

Administrators must review application operation using
the available logs, Docker utilities, and host monitoring tools.

Acceptable resource utilization and response times should
be established through deployment testing.

#### Issue Escalation

Report significant or persistent issues to the designated
system administrator.

Include:

- Date and time of the issue.
- Affected application service.
- Relevant error messages.
- Observed application behavior.
- Available resource measurements.
- Troubleshooting steps already completed.
- Recommended corrective actions, when known.

Record significant incidents and corrective actions
in the appropriate maintenance documentation.

#### Related Documentation

- Section 8.4 - Managing AI Request Limits.
- Section 8.5 - Managing Testing and Production Modes.
- Section 9 - Troubleshooting Articles.
- Section 10 - Knowledgebase Maintenance.
- Section 8.4 of the deployment guide - Container Management.
- Section 10.3 of the deployment guide - Routine Maintenance.
- Section 10.5 of the deployment guide - Resource Monitoring.
- Section 11 of the deployment guide - Troubleshooting.

### 8.7 Managing Educational AI Usage

**Category:** Instructor Support

**Audience:** Instructors

The application is intended to supplement classroom instruction and encourage independent problem-solving.

Instructors should:

- Establish acceptable AI usage guidelines.
- Communicate academic integrity expectations.
- Review AI-generated responses periodically.
- Identify inaccurate or inappropriate responses.
- Recommend improvements to AI prompt configuration.
- Encourage students to verify information using course materials.

AI-generated responses should not be considered a replacement for instructor guidance.

### 8.8 Additional Administrative Resources

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

The following project documents provide additional
administrative and technical information.

#### Project Documentation

| Resource | Description |
|---|---|
| [Project README](../README.md) | Project overview, features, architecture, configuration, installation, and testing instructions. |
| [Deployment Guide](deployment-guide.md) | Detailed installation, deployment, configuration, security, maintenance, and troubleshooting procedures. |
| [Development Log](development-log.md) | Development history, technical decisions, implementation changes, and testing results. |
| [Project Proposal](../proposal.md) | Original project objectives, requirements, scope, and development plan. |
| [Meeting Minutes](../meeting-minutes/) | Project discussions, team decisions, progress updates, and assigned responsibilities. |

#### Using Administrative Resources

Administrators should:

- Use the deployment guide as the primary technical
  reference for installation and maintenance.
- Review the README for current application features
  and configuration requirements.
- Consult the development log when investigating
  previous changes or technical decisions.
- Review the project proposal for original objectives
  and project requirements.
- Consult meeting minutes when reviewing historical
  project decisions.
- Verify that documentation reflects the deployed
  application version.

#### UVDesk Publication Requirements

When transferring articles into UVDesk:

- Replace relative repository links with appropriate
  accessible URLs.
- Verify that documentation links function correctly.
- Confirm that the intended audience has appropriate
  access permissions.
- Maintain consistency between published articles
  and repository documentation.
- Remove confidential information before publication.

Administrative documentation must not expose confidential
credentials or sensitive server configuration information.

Historical project documents should be preserved and
should not be treated as current deployment instructions
when newer documentation is available.

#### Related Documentation

- Section 5.4 - Related Project Documentation.
- Section 6.4 - Create Knowledgebase Articles.
- Section 10 - Knowledgebase Maintenance.
- Section 10.7 of the deployment guide -
  Maintenance Documentation.

## 9. Troubleshooting Articles

The following articles provide solutions to common problems encountered when using or maintaining the CPT Discord Help Bot.

### 9.1 Bot Is Offline

**Category:** Troubleshooting

**Audience:** Students and Instructors

**Problem:** The Discord bot appears offline.

#### Possible Causes

- The Python application is not running.
- The bot container is stopped.
- The Docker Engine is unavailable.
- The hosting system is unavailable.
- The application has lost its connection to Discord.
- The Discord bot token is missing or invalid.
- Internet connectivity is unavailable.
- An application startup error has occurred.

#### Student Resolution

1. Verify that the bot appears offline.
2. Wait briefly in case the application is reconnecting.
3. Notify the instructor if the issue continues.
4. Provide the approximate time when the issue occurred.

Students should not attempt to restart or modify the
application without authorization.

#### Administrator Resolution

**Step 1 - Verify container status**

For Docker deployments, run:

```bash
docker compose ps -a
```

Verify that the bot and Ollama containers are running.

**Step 2 - Review application logs**

```bash
docker compose logs --tail 100 bot
```

Review the logs for authentication errors, configuration
warnings, and unexpected application failures.

**Step 3 - Verify Discord configuration**

Confirm that:

- The Discord bot token is configured.
- The token remains valid.
- Message Content Intent is enabled.
- The application has internet connectivity.
- The bot is installed on the intended Discord server.

A missing or whitespace-only Discord bot token causes
the application to log the following error:

```text
DISCORD_TOKEN is not configured.
```

The application exits with status code 1.

Never display or publish the private Discord bot token.

**Step 4 - Restore application operation**

If the bot container is stopped, start it:

```bash
docker compose start bot
```

If the environment configuration was changed, recreate
the bot container:

```bash
docker compose up -d --force-recreate bot
```

If application source code was changed, rebuild the
bot container:

```bash
docker compose up -d --build bot
```

For optional GPU deployments, use both Compose
configuration files consistently.

#### Local Python Installation

For installations that do not use Docker:

- Verify that the Python virtual environment is active.
- Verify that the required dependencies are installed.
- Verify the private environment configuration.
- Review the terminal output for startup errors.
- Restart the Python application if necessary.

Do not start another instance of the bot while an
existing instance is operating with the same token.

#### Recovery Validation

After restoring application operation, verify that:

- [ ] The bot appears online in Discord.
- [ ] Application logs indicate a successful connection.
- [ ] The bot responds to `!ask help`.
- [ ] Normal questions receive the expected response
      for the configured operating mode.
- [ ] No unexpected application errors are reported.

Observe the configured request cooldown between tests.

#### Related Documentation

- Section 7.8 - Reporting Technical Issues.
- Section 8.1 - Configuring Discord Bot Permissions.
- Section 8.3 - Configuring Application Settings.
- Section 8.6 - Monitoring Application Operation.
- Section 8.4 of the deployment guide - Container Management.
- Section 11.1 of the deployment guide -
  Discord Bot Fails to Connect.

### 9.2 Bot Does Not Respond

**Category:** Troubleshooting

**Audience:** Students and Instructors

**Problem:** The bot appears online but does not respond
to student questions.

#### Possible Causes

- Incorrect command syntax.
- Missing question text.
- Unauthorized Discord channel.
- Insufficient Discord permissions.
- Message Content Intent is disabled.
- An active request cooldown.
- An existing AI request.
- The concurrent AI request limit has been reached.
- The message was submitted by another Discord bot.
- An unexpected application error.

#### Student Resolution

**Step 1 - Verify command syntax**

Use the lowercase `!ask` command followed by a space
and a question.

```text
!ask What is Python?
```

| Command | Expected Behavior |
|---|---|
| `!ask What is Python?` | Processes the question when permitted. |
| `!ASK What is Python?` | Ignored. |
| `!askWhat is Python?` | Ignored. |
| `What is Python?` | Ignored. |
| `!ask` | Requests additional question text in a permitted channel. |

If the question is missing, the bot responds:

```text
Please include a question after !ask.
```

**Step 2 - Verify the Discord channel**

Submit the question in the designated coursework channel.

Unauthorized channel requests are silently ignored
when the application is operating in production mode.

**Step 3 - Verify request availability**

- Wait for the request cooldown to expire.
- Allow any existing AI request to finish.
- Wait briefly if the AI is busy.
- Avoid repeatedly submitting the same question.

**Step 4 - Test a built-in response**

```text
!ask help
```

Built-in responses do not require an Ollama connection.

If the help command works but normal coursework questions
fail, the issue may involve AI connectivity, model
availability, or AI request processing.

**Step 5 - Report the issue**

Contact the instructor if the problem continues.

Include the command, Discord channel, approximate time,
and any error messages received.

#### Administrator Resolution

**Step 1 - Verify Discord permissions**

Confirm that:

- Message Content Intent is enabled.
- The bot can view the designated channel.
- The bot can send messages in the designated channel.
- Channel-specific permission overrides are correct.
- Thread permissions are configured when applicable.

**Step 2 - Verify application configuration**

Review the following settings in the private `.env` file:

- `TEST_MODE`
- `ALLOWED_CHANNEL_IDS`
- `REQUEST_COOLDOWN`
- `MAX_CONCURRENT_REQUESTS`

Test mode bypasses application channel restrictions
and concurrent AI request limits.

Request cooldowns remain active in both operating modes.

Messages from other Discord bots are intentionally ignored.

**Step 3 - Review application logs**

For Docker deployments, run:

```bash
docker compose logs --tail 100 bot
```

Monitor application activity while submitting a test question:

```bash
docker compose logs -f bot
```

Press Ctrl+C to stop following the logs.

#### Application Log Messages

| Log Message | Meaning |
|---|---|
| `Returning a local response` | A built-in response was selected. |
| `Received a student question` | A normal question was accepted for processing. |
| `Ignoring request from unauthorized channel` | A production channel restriction rejected the request. |
| `Unexpected error processing AI response` | An unexpected error occurred during AI response processing. |

Unauthorized channel messages are logged at the DEBUG
level and may not appear in normal application logs.

**Step 4 - Apply configuration changes**

If environment settings were modified, recreate the
bot container:

```bash
docker compose up -d --force-recreate bot
```

For local Python installations, restart the application
using the updated environment configuration.

Do not start multiple instances using the same
Discord bot token.

**Step 5 - Run automated tests if necessary**

From the project directory, using the configured
Python development environment, run:

```bash
python test_bot.py
```

Run the Ollama client unit tests:

```bash
python -m unittest -v test_ollama_client
```

Automated tests help identify application logic problems
but do not independently verify live Discord permissions
or Docker deployment operation.

#### Recovery Validation

After resolving the issue, verify that:

- [ ] Valid commands receive responses.
- [ ] Built-in responses function correctly.
- [ ] Empty questions receive the expected warning.
- [ ] Incorrect commands are ignored.
- [ ] Messages from other bots are ignored.
- [ ] Authorized channels function correctly.
- [ ] Unauthorized production channels are ignored.
- [ ] Request cooldowns function correctly.
- [ ] Normal coursework questions receive the expected
      response for the configured operating mode.
- [ ] Application logs contain no unresolved errors.

Observe the configured cooldown between tests.

Perform administrative configuration tests only in
an isolated or approved testing environment.

#### Related Documentation

- Section 7.3 - Using the Ask Command.
- Section 7.5 - Understanding Request Cooldowns.
- Section 7.6 - Understanding AI Busy Messages.
- Section 7.8 - Reporting Technical Issues.
- Section 7.9 - Using Built-in Bot Responses.
- Section 8.1 - Configuring Discord Bot Permissions.
- Section 8.2 - Managing Authorized Discord Channels.
- Section 11.2 of the deployment guide -
  Bot Is Online but Does Not Respond.

### 9.3 Bot Returns Test Mode Responses

**Category:** Troubleshooting

**Audience:** Students and Instructors

**Problem:** The bot returns the following message instead
of an AI-generated response:

```text
Your question was received! Running in test mode.
```

#### Cause

The application is operating in test mode.

Test mode allows Discord communication to be tested
without requiring a functioning Ollama AI server.

The application defaults to test mode when the
`TEST_MODE` environment variable is not configured.

Built-in responses remain available in both operating modes.

#### Student Resolution

Notify the instructor if AI-generated responses
are expected.

The test mode confirmation indicates that the bot
has received and processed the command successfully.

Students should not attempt to modify the application
configuration.

#### Administrator Resolution

**Step 1 - Verify production readiness**

Before enabling production mode, confirm that:

- Ollama is running and reachable.
- The required AI model is installed.
- The Discord bot is connected successfully.
- Authorized Discord channel IDs are configured.
- Request management settings are valid.
- Production deployment has been approved.

**Step 2 - Verify Ollama availability**

For Docker deployments, display container status:

```bash
docker compose ps
```

Verify that the Ollama container is running and healthy.

Display installed AI models:

```bash
docker compose exec project_ollama ollama list
```

The configured AI model should appear in the list.

The recommended custom model is `helpbot`.

**Step 3 - Update the operating mode**

Open the private `.env` configuration file.

Locate the `TEST_MODE` setting and update it:

```env
TEST_MODE=false
```

Save the configuration file.

Do not modify unrelated environment settings.

**Step 4 - Apply the configuration change**

For Docker deployments, recreate the bot container:

```bash
docker compose up -d --force-recreate bot
```

Restarting an existing container does not apply
updated environment variables from the `.env` file.

For optional GPU deployments, use both Compose
configuration files consistently.

For local Python installations, stop and restart
the application using the updated configuration.

**Step 5 - Verify the active operating mode**

For Docker deployments, run:

```bash
docker compose exec bot python -c "import os; print(os.getenv('TEST_MODE'))"
```

Expected output:

```text
false
```

This command displays only the operating mode setting
and does not expose the Discord bot token.

Review recent application logs:

```bash
docker compose logs --tail 100 bot
```

**Step 6 - Submit a production test question**

Submit a normal coursework question in an authorized
Discord channel:

```text
!ask What is Python?
```

The application should return an AI-generated response
when Ollama and the configured model are functioning.

Do not use a built-in response such as `!ask help`
to verify AI connectivity.

Built-in responses do not require the Ollama server.

#### Continued Test Mode Responses

If the application continues returning test mode
responses, verify that:

- The correct `.env` file was modified.
- The configuration file was saved.
- The correct application instance was updated.
- The bot container was recreated.
- An existing environment variable is not overriding
  the intended configuration in a local installation.
- Another bot instance is not operating with the
  same Discord bot token.

#### Recovery Validation

- [ ] The active operating mode is set to false.
- [ ] The Discord bot remains connected.
- [ ] Ollama is running and reachable.
- [ ] The configured AI model is available.
- [ ] Normal coursework questions receive AI responses.
- [ ] Built-in responses continue to function.
- [ ] Unauthorized channel requests are ignored.
- [ ] Request cooldowns function correctly.
- [ ] Concurrent AI request limits are enforced.
- [ ] Application logs contain no unresolved errors.

#### Important Considerations

Test mode bypasses application channel restrictions
and concurrent AI request protection.

Request cooldowns remain active in both operating modes.

Do not enable production mode until the required
configuration and deployment prerequisites are satisfied.

If production testing fails, administrators may
temporarily restore test mode while investigating
the problem.

Restore the intended operating mode after troubleshooting.

#### Related Documentation

- Section 8.2 - Managing Authorized Discord Channels.
- Section 8.3 - Configuring Application Settings.
- Section 8.4 - Managing AI Request Limits.
- Section 8.5 - Managing Testing and Production Modes.
- Section 6.4 of the deployment guide - Testing Mode.
- Section 6.5 of the deployment guide - Production Mode.
- Section 11.3 of the deployment guide -
  Test Mode Responses.

### 9.4 Ollama Connection Errors

**Category:** Troubleshooting

**Audience:** Instructors and System Administrators

**Problem:** The application cannot communicate with
the Ollama AI server.

The application may return the following message:

```text
Unable to connect to the AI server. Please try again later.
```

#### Possible Causes

- Ollama is not running.
- The Ollama container is stopped.
- The Ollama container is unhealthy.
- The configured server address is incorrect.
- The configured server port is incorrect.
- Docker network connectivity is unavailable.
- Network or firewall restrictions prevent communication.
- The remote Ollama server is unavailable.
- Environment configuration changes have not been applied.

#### Administrator Resolution

**Step 1 - Verify Ollama container status**

For Docker deployments, run:

```bash
docker compose ps -a
```

Verify that the `project_ollama` service is running
and reports a healthy status.

If the Ollama service is stopped, start it:

```bash
docker compose up -d project_ollama
```

The Docker health check verifies that the Ollama
server responds to the `ollama list` command.

A healthy status does not guarantee that the required
AI model is installed or that AI generation succeeds.

**Step 2 - Verify the Ollama server configuration**

Review the `OLLAMA_HOST` setting in the private
`.env` configuration file.

For the recommended Docker deployment, use:

```env
OLLAMA_HOST=http://project_ollama:11434/
```

For a local Python installation with Ollama running
directly on the same host, use:

```env
OLLAMA_HOST=http://localhost:11434/
```

For an approved remote Ollama server, use its
authorized network address and port.

Do not use `localhost` to connect from the bot
container to the separate Ollama container.

Inside the bot container, `localhost` refers to
the bot container itself.

**Step 3 - Verify Docker network connectivity**

The bot and Ollama services communicate through
the shared Docker bridge network:

```text
llm_project_net
```

Inspect the network configuration:

```bash
docker network inspect llm_project_net
```

Verify that both application containers are
connected to the network.

The recommended Docker configuration does not
publish the Ollama API port to the host.

Publishing the Ollama API port is not required
for communication between the application containers.

**Step 4 - Test Ollama API connectivity**

With both containers running, execute the following
command from the project directory:

```bash
docker compose exec bot python -c "import os, httpx; url = os.environ['OLLAMA_HOST'].rstrip('/') + '/api/tags'; response = httpx.get(url, timeout=10); response.raise_for_status(); print(response.status_code)"
```

Expected output:

```text
200
```

A successful response confirms that the bot container
can communicate with the configured Ollama API.

This test does not verify AI response generation
or confirm that the required model is installed.

**Step 5 - Review application logs**

Display recent Discord bot logs:

```bash
docker compose logs --tail 100 bot
```

Display recent Ollama server logs:

```bash
docker compose logs --tail 100 project_ollama
```

Review the logs for connection failures, request
timeouts, API errors, and unexpected failures.

#### Application Error Messages

| Log Message Prefix | Meaning |
|---|---|
| `Ollama connection error:` | A connection or HTTP request failure occurred. |
| `Ollama request timed out:` | The AI request exceeded an HTTP timeout. |
| `Ollama API error:` | The Ollama API returned an error. |
| `Unexpected error communicating with Ollama` | An unexpected AI integration error occurred. |

The Ollama client is configured with an HTTP timeout
of 120 seconds.

A timeout does not necessarily indicate that the
Ollama server is offline.

Server workload, model loading, and insufficient
hardware resources may also contribute to timeouts.

**Step 6 - Apply configuration corrections**

If the environment configuration was modified,
recreate the bot container:

```bash
docker compose up -d --force-recreate bot
```

For local Python installations, stop and restart
the application using the updated configuration.

For optional GPU deployments, use both Compose
configuration files consistently.

**Step 7 - Verify AI model availability**

Display installed AI models:

```bash
docker compose exec project_ollama ollama list
```

The configured custom model, `helpbot`, should
appear when the recommended configuration is used.

If the required model is missing, refer to
Section 9.5.

**Step 8 - Submit a production test question**

After restoring connectivity, submit a normal
coursework question in an authorized Discord channel:

```text
!ask What is Python?
```

The application should return an AI-generated
response when operating in production mode.

Test mode and built-in responses do not verify
Ollama connectivity.

#### Local and Remote Ollama Installations

For installations that do not use Docker:

- Verify that the Ollama service is running.
- Verify the configured server address and port.
- Verify network connectivity.
- Review the Ollama server logs.
- Verify applicable firewall restrictions.
- Confirm that the required AI model is installed.

Remote Ollama servers must be approved and
appropriately protected against unauthorized access.

Do not disable firewall protections or expose
the Ollama API publicly as a troubleshooting shortcut.

#### Recovery Validation

- [ ] The Ollama server is running.
- [ ] The Ollama container is healthy when using Docker.
- [ ] The configured server address is correct.
- [ ] Network connectivity is functioning.
- [ ] The Ollama API responds successfully.
- [ ] The configured AI model is available.
- [ ] Production questions receive AI responses.
- [ ] Built-in responses continue to function.
- [ ] Application logs contain no unresolved errors.
- [ ] The intended operating mode is restored.

Perform service interruption and connection failure
tests only in an isolated or approved testing environment.

#### Related Documentation

- Section 8.3 - Configuring Application Settings.
- Section 8.5 - Managing Testing and Production Modes.
- Section 8.6 - Monitoring Application Operation.
- Section 9.5 - AI Model Not Found.
- Section 9.6 - Slow AI Responses.
- Section 8 of the deployment guide - Starting the Container.
- Section 11.4 of the deployment guide -
  Ollama Connection Troubleshooting.

### 9.5 AI Model Not Found

**Category:** Troubleshooting

**Audience:** Instructors and System Administrators

**Problem:** Ollama cannot locate the configured AI model.

#### Possible Causes

- The required AI model has not been installed.
- The configured model name or tag is incorrect.
- The custom `helpbot` model has not been created.
- The required base model is unavailable.
- The application is connected to the wrong Ollama server.
- Persistent model storage has been removed.
- Environment configuration changes have not been applied.

#### Application Error Messages

If Ollama returns an API error because the configured
model cannot be located, the application returns:

```text
The AI server returned an error. Please try again later.
```

This message is also used for other Ollama API errors
and does not independently confirm that a model is missing.

If the configured model value is empty, the application
returns:

```text
The AI model has not been configured yet.
```

Review the application logs to determine the actual
cause of the failure.

#### Administrator Resolution

**Step 1 - Verify Ollama availability**

For Docker deployments, run:

```bash
docker compose ps
```

Verify that the Ollama service is running and healthy.

If necessary, start the Ollama service:

```bash
docker compose up -d project_ollama
```

Wait until the service reports a healthy status.

**Step 2 - Review installed AI models**

```bash
docker compose exec project_ollama ollama list
```

The recommended deployment uses the following models:

| Model | Purpose |
|---|---|
| `qwen3.5:9b` | Base AI model |
| `helpbot` | Custom educational AI model |

The custom model includes the project's educational
guidelines, response formatting instructions, and
model parameters.

**Step 3 - Verify application configuration**

Review the `OLLAMA_MODEL` setting in the private
`.env` configuration file.

The recommended configuration is:

```env
OLLAMA_MODEL=helpbot
```

The configured model name and tag must correspond
to an available model on the configured Ollama server.

If `OLLAMA_MODEL` is not defined, the application
defaults to `helpbot`.

An explicitly empty value does not use the default.

**Step 4 - Install the required base model**

If the base model is missing, run:

```bash
docker compose exec project_ollama ollama pull qwen3.5:9b
```

Model installation requires sufficient disk space
and internet connectivity to download model files.

Wait until the download completes successfully.

**Step 5 - Create the custom AI model**

The custom model configuration is stored in:

```text
modelfiles/helpbot_modelfile.txt
```

The Docker configuration mounts the Modelfile
directory inside the Ollama container at:

```text
/modelfiles
```

Create the custom model:

```bash
docker compose exec project_ollama ollama create helpbot -f /modelfiles/helpbot_modelfile.txt
```

Verify that the custom model was created successfully:

```bash
docker compose exec project_ollama ollama list
```

The `helpbot` model should appear in the installed
model list.

**Step 6 - Verify the custom model configuration**

Display the custom model configuration:

```bash
docker compose exec project_ollama ollama show --modelfile helpbot
```

Verify that the model contains the intended educational
instructions and model parameters.

Test the custom model directly:

```bash
docker compose exec project_ollama ollama run helpbot
```

Submit a simple coursework question:

```text
What is Python?
```

Enter `/bye` to exit the interactive Ollama session.

A successful direct model test confirms that Ollama
can generate a response independently of Discord.

**Step 7 - Apply application configuration changes**

If the environment configuration was modified,
recreate the bot container:

```bash
docker compose up -d --force-recreate bot
```

For local Python installations, stop and restart
the application using the updated configuration.

For optional GPU deployments, use both Compose
configuration files consistently.

**Step 8 - Review application logs**

```bash
docker compose logs --tail 100 bot
```

Review the logs for the following message prefixes:

| Log Message | Meaning |
|---|---|
| `No Ollama model has been configured` | The configured model value is empty. |
| `Ollama API error:` | Ollama returned an API error that may include model availability information. |
| `Ollama connection error:` | The application encountered a connection or HTTP request failure. |

If connection errors are reported, refer to
Section 9.4.

**Step 9 - Verify Discord integration**

With the application operating in production mode,
submit a normal coursework question in an authorized
Discord channel:

```text
!ask What is Python?
```

Verify that an AI-generated response is returned.

Test mode and built-in responses do not verify
AI model availability.

#### Persistent Model Storage

The Docker configuration uses the named volume:

```text
ollama-data
```

The volume is mounted inside the Ollama container at:

```text
/root/.ollama
```

This volume preserves downloaded and custom AI models
when containers are stopped or recreated.

Avoid removing the volume unless model data removal
is intentional and approved.

The following command removes the project's
associated named volumes and may delete stored models:

```bash
docker compose down -v
```

This command is not required for routine troubleshooting.

If the model storage volume is removed, the required
base and custom models may need to be restored or
created again.

#### Updating the Custom Model

Changes to `helpbot_modelfile.txt` do not automatically
update an existing custom model.

After approved Modelfile changes, recreate the model:

```bash
docker compose exec project_ollama ollama create helpbot -f /modelfiles/helpbot_modelfile.txt
```

Verify the updated model configuration and perform
direct model and Discord integration tests.

#### Local and Remote Ollama Installations

For installations that do not use Docker:

- Verify installed models using `ollama list`.
- Verify the configured model name and tag.
- Install the required base model if necessary.
- Create the custom model using the appropriate
  local Modelfile path.
- Verify that the application connects to the
  intended Ollama server.

For remote Ollama installations, model management
must be performed on the appropriate server by an
authorized administrator.

#### Recovery Validation

- [ ] The Ollama server is running and reachable.
- [ ] The required base model is installed.
- [ ] The custom `helpbot` model is available.
- [ ] The configured model name is correct.
- [ ] The custom model configuration is correct.
- [ ] Direct Ollama model testing succeeds.
- [ ] Production Discord questions receive AI responses.
- [ ] Educational response guidelines are evaluated.
- [ ] Persistent model storage remains available.
- [ ] Application logs contain no unresolved errors.
- [ ] The intended operating mode is restored.

#### Related Documentation

- Section 8.3 - Configuring Application Settings.
- Section 8.5 - Managing Testing and Production Modes.
- Section 9.4 - Ollama Connection Errors.
- Section 9.6 - Slow AI Responses.
- Section 8.2 of the deployment guide - AI Model Setup.
- Section 8.5 of the deployment guide - Persistent Storage.
- Section 11.5 of the deployment guide -
  AI Model Not Found.

### 9.6 Slow AI Responses

**Category:** Troubleshooting

**Audience:** Students and Instructors

**Problem:** The application takes longer than expected
to return AI-generated responses.

#### Possible Causes

- Initial AI model loading.
- High server resource utilization.
- Large or complex questions.
- Insufficient available memory.
- Network latency.
- CPU-based AI processing.
- Insufficient available GPU memory.
- Multiple concurrent AI requests.
- Large AI model context requirements.
- Other applications consuming server resources.

#### Student Resolution

Students should:

- Allow the bot sufficient time to respond.
- Avoid submitting duplicate questions.
- Use clear and focused questions.
- Allow existing AI requests to finish.
- Observe the configured request cooldown.
- Notify the instructor if response delays continue.

Initial responses may take longer because Ollama
may need to load the AI model into memory.

If an AI request times out, the application returns:

```text
The AI server took too long to respond. Please try again later.
```

Wait briefly before submitting another question.

#### Administrator Resolution

**Step 1 - Verify container status**

For Docker deployments, run:

```bash
docker compose ps
```

Verify that both application services are running
and that the Ollama service reports a healthy status.

**Step 2 - Monitor container resource utilization**

```bash
docker compose stats --no-stream
```

For continuous resource monitoring, run:

```bash
docker compose stats
```

Press Ctrl+C to stop monitoring.

Review the following resources:

- CPU utilization.
- System memory consumption.
- Available system memory.
- Network activity.
- Available disk space.
- GPU utilization when applicable.
- Available GPU memory when applicable.

For supported NVIDIA GPU deployments, run the
following command on the host:

```bash
nvidia-smi
```

**Step 3 - Verify AI model loading**

Display currently loaded AI models:

```bash
docker compose exec project_ollama ollama ps
```

Review the model's reported memory requirements
and processor allocation.

A model may not appear in the list when it is
idle or has been unloaded from memory.

CPU-based processing may result in longer response
times than supported GPU-accelerated processing.

**Step 4 - Review AI model configuration**

The recommended custom AI model uses the following
configuration:

| Parameter | Configured Value |
|---|---|
| Base model | `qwen3.5:9b` |
| Custom model | `helpbot` |
| Context window (`num_ctx`) | 32768 tokens |
| Maximum generated tokens (`num_predict`) | 512 tokens |
| Thinking mode | Disabled by the application |

The configured context window may increase memory
requirements depending on the workload and hardware.

The application also specifies `num_predict=512`
when submitting questions to Ollama.

This output limit helps control response length
but may result in incomplete answers to complex
questions.

Changes to model parameters should be evaluated
before being applied to a production deployment.

**Step 5 - Review request management settings**

The recommended environment configuration is:

```env
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

The request cooldown limits how frequently an
individual student can submit accepted questions.

The concurrent request limit controls how many
AI requests the application processes simultaneously.

Increasing the concurrent request limit may increase
server resource consumption and response times.

The application rejects excess concurrent AI requests
rather than placing them into a waiting queue.

Built-in responses do not consume AI request slots.

Retain the default request limits until server
performance has been evaluated.

**Step 6 - Review application logs**

Display recent Discord bot logs:

```bash
docker compose logs --tail 100 bot
```

Display recent Ollama server logs:

```bash
docker compose logs --tail 100 project_ollama
```

Review the logs for:

- AI request timeouts.
- Model loading errors.
- Memory allocation failures.
- Connection errors.
- Ollama API errors.
- Unexpected application failures.

The application logs AI request timeouts using
the following message prefix:

```text
Ollama request timed out:
```

#### HTTP Timeout Configuration

The Ollama API client is configured with an HTTP
timeout of 120 seconds in `ollama_client.py`.

This timeout is not a guaranteed maximum total
response time.

The timeout is currently defined in the Python
source code rather than the `.env` configuration file.

Increasing the timeout does not improve AI processing
performance and may cause students to wait longer
before receiving a failure notification.

Investigate the underlying performance problem before
considering timeout changes.

**Step 7 - Test the AI model directly**

Test the custom model independently of Discord:

```bash
docker compose exec project_ollama ollama run helpbot
```

Submit a simple coursework question:

```text
What is Python?
```

Observe the response time and server resource usage.

Repeat the test using a comparable question to
evaluate performance after the model has loaded.

Enter `/bye` to exit the interactive Ollama session.

If direct Ollama responses are also slow, investigate
the AI server, model configuration, and available
hardware resources.

If direct Ollama responses are acceptable but Discord
responses remain slow, investigate application
processing and network connectivity.

Perform direct model testing only when authorized
and avoid interfering with active student requests.

#### Performance Improvement Recommendations

Administrators may consider:

- Reducing unnecessary server workloads.
- Maintaining conservative concurrent request limits.
- Providing additional system memory.
- Using supported GPU acceleration.
- Evaluating model context requirements.
- Evaluating smaller AI models when appropriate.
- Improving network connectivity.
- Reviewing recurring timeout and resource problems.

Model changes require educational response quality
and application compatibility testing.

Do not change the configured model or model parameters
without evaluating the impact on application behavior.

If the Modelfile is modified, the custom model must
be recreated before the changes take effect.

Refer to Section 9.5 for custom model creation
instructions.

#### Applying Configuration Changes

If environment configuration settings are modified,
recreate the bot container:

```bash
docker compose up -d --force-recreate bot
```

If Python source code is modified, rebuild the
bot container:

```bash
docker compose up -d --build bot
```

For optional GPU deployments, use both Compose
configuration files consistently.

For local Python installations, restart the application
after applying approved configuration or source changes.

#### Recovery Validation

- [ ] Both application services are running.
- [ ] Ollama reports a healthy status.
- [ ] The configured AI model is available.
- [ ] Direct AI model testing succeeds.
- [ ] CPU and memory utilization remain acceptable.
- [ ] GPU resources are available when applicable.
- [ ] Request management settings are appropriate.
- [ ] AI response times have been evaluated.
- [ ] Production Discord questions receive AI responses.
- [ ] Educational response quality remains acceptable.
- [ ] Application logs contain no unresolved errors.
- [ ] The intended operating mode is restored.

#### Known Limitations

The application does not currently guarantee a
specific AI response time.

Performance depends on available hardware, model
configuration, server workload, and question complexity.

The application does not currently provide automated
performance reporting or historical response time metrics.

Final production performance benchmarks and supported
concurrent student capacity remain pending.

#### Related Documentation

- Section 7.5 - Understanding Request Cooldowns.
- Section 7.6 - Understanding AI Busy Messages.
- Section 8.4 - Managing AI Request Limits.
- Section 8.6 - Monitoring Application Operation.
- Section 9.4 - Ollama Connection Errors.
- Section 9.5 - AI Model Not Found.
- Section 10.5 of the deployment guide - Resource Monitoring.
- Section 11.6 of the deployment guide -
  Slow AI Responses.

### 9.7 Request Cooldown and AI Busy Messages

**Category:** Troubleshooting

**Audience:** Students and Instructors

**Problem:** The application temporarily rejects a
student question because of request management restrictions.

These restrictions help prevent excessive requests,
protect AI server resources, and maintain application
stability.

#### Request Cooldown Messages

The application may return a message similar to:

```text
Please wait 8.5 seconds before asking another question.
```

The displayed duration represents the remaining
cooldown time for the individual student.

The default request cooldown is 10 seconds.

Cooldowns are tracked independently for each student
using their Discord user ID.

The cooldown begins when a question is accepted,
rather than when the AI response is completed.

Request cooldowns apply to:

- Normal coursework questions.
- Built-in responses.
- Test mode requests.
- Production mode requests.

Rejected requests do not restart the cooldown timer.

#### Overlapping AI Request Messages

The application may return:

```text
You already have an AI request in progress.
```

This message indicates that the student already
has an active AI request.

Each student may have only one active AI request,
regardless of the configured concurrent request limit.

The student must wait until the existing AI request
has completed before submitting another AI request.

#### AI Busy Messages

The application may return:

```text
The AI is currently busy. Please try again shortly.
```

This message indicates that the application's global
concurrent AI request limit has been reached.

The default concurrent AI request limit is one.

When the limit is reached, additional AI requests
are rejected rather than placed into a waiting queue.

#### Request Restriction Comparison

| Restriction | Scope | Default |
|---|---|---|
| Request cooldown | Individual student | 10 seconds |
| Overlapping AI requests | Individual student | One active AI request |
| Concurrent AI requests | Entire application | One active AI request |

The application checks the student's cooldown before
checking AI request availability.

Built-in responses bypass AI concurrency restrictions
but remain subject to request cooldowns.

#### Student Resolution

Students should:

- Wait for the displayed cooldown duration to expire.
- Allow existing AI requests to finish.
- Wait briefly when the AI is busy.
- Avoid repeatedly submitting duplicate questions.
- Use clear and focused coursework questions.
- Report persistent request management problems
  to the instructor.

Cooldown and AI busy messages are expected application
behavior and do not necessarily indicate an error.

#### Administrator Resolution

**Step 1 - Verify request management configuration**

Review the following settings in the private
`.env` configuration file:

```env
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

| Setting | Valid Values |
|---|---|
| `REQUEST_COOLDOWN` | Finite, non-negative numbers |
| `MAX_CONCURRENT_REQUESTS` | Positive integers |

Setting the cooldown to zero disables cooldown
protection.

Setting the concurrent request limit to zero is
invalid.

**Step 2 - Review configuration warnings**

Invalid cooldown values cause the application to
use its default cooldown of 10 seconds.

The application logs:

```text
Invalid REQUEST_COOLDOWN configuration. Using default cooldown of 10 seconds.
```

Invalid concurrent request limits cause the
application to use its default limit of one.

The application logs:

```text
Invalid MAX_CONCURRENT_REQUESTS configuration. Using default limit of 1.
```

For Docker deployments, review recent application logs:

```bash
docker compose logs --tail 100 bot
```

**Step 3 - Verify the operating mode**

| Request Management Feature | Test Mode | Production Mode |
|---|---|---|
| Request cooldown | Active | Active |
| Overlapping AI request protection | Bypassed | Active |
| Concurrent AI request limit | Bypassed | Active |

Production concurrency restrictions apply to
requests requiring AI processing.

Test mode cannot be used to validate live AI
concurrency restrictions.

**Step 4 - Evaluate server performance**

Frequent AI busy messages may indicate that:

- Multiple students are submitting questions.
- AI requests require additional processing time.
- The server is experiencing high resource utilization.
- The configured concurrent request limit is being reached.

Display current container resource usage:

```bash
docker compose stats --no-stream
```

Review CPU utilization, memory consumption, AI
response times, and available GPU resources.

Do not increase concurrent request limits without
evaluating server performance.

**Step 5 - Investigate persistent AI busy messages**

If AI busy messages continue longer than expected:

- Verify that Ollama is running and reachable.
- Review the Discord bot and Ollama logs.
- Investigate slow AI responses.
- Check for AI request timeouts.
- Verify that accepted AI requests eventually complete.

The application releases active AI request slots
after normal completion or failure through its
request cleanup procedure.

An unusually long-running request may continue
occupying an available request slot.

**Step 6 - Apply configuration changes**

If approved environment configuration changes
are required, recreate the bot container:

```bash
docker compose up -d --force-recreate bot
```

For optional GPU deployments, use both Compose
configuration files consistently.

For local Python installations, stop and restart
the application using the updated configuration.

#### Recovery Validation

- [ ] Individual student cooldowns function correctly.
- [ ] Cooldowns remain independent between students.
- [ ] Rejected requests do not restart cooldown timers.
- [ ] Invalid configuration values use the defaults.
- [ ] Overlapping AI requests are rejected.
- [ ] Global concurrent request limits are enforced.
- [ ] Built-in responses do not consume AI request slots.
- [ ] Built-in responses remain subject to cooldowns.
- [ ] Active request slots are released after completion.
- [ ] Active request slots are released after failures.
- [ ] Application resource utilization remains acceptable.
- [ ] The intended production configuration is restored.

Perform concurrency and configuration failure tests
only in an isolated or approved testing environment.

#### Known Limitations

Request cooldowns and active request information
are maintained in application memory.

Restarting the application clears this information.

The application does not currently provide:

- A waiting queue for AI requests.
- Persistent request cooldown tracking.
- Distributed request management across multiple
  application instances.
- Automatic adjustment of concurrent request limits.

The default concurrent request limit should remain
unchanged until production performance testing
has been completed.

#### Related Documentation

- Section 7.5 - Understanding Request Cooldowns.
- Section 7.6 - Understanding AI Busy Messages.
- Section 8.4 - Managing AI Request Limits.
- Section 8.5 - Managing Testing and Production Modes.
- Section 9.6 - Slow AI Responses.
- Section 9.3 of the deployment guide -
  Request Cooldown Testing.
- Section 9.6 of the deployment guide -
  Concurrent Request Testing.
- Section 11.7 of the deployment guide -
  Request Cooldown Troubleshooting.
- Section 11.8 of the deployment guide -
  AI Busy Troubleshooting.

### 9.8 Incorrect or Inappropriate AI Responses

**Category:** Troubleshooting

**Audience:** Students and Instructors

**Problem:** AI-generated responses may occasionally
contain inaccurate, incomplete, misleading, or
inappropriate information.

The application is intended to supplement classroom
instruction rather than replace instructors, course
materials, or independent problem-solving.

#### Possible Issues

- Incorrect technical explanations.
- Incomplete answers.
- Incorrect or outdated command examples.
- Inaccurate programming examples.
- Inappropriate coursework assistance.
- Missing safety warnings.
- Incorrect Discord response formatting.
- Responses that do not follow educational guidelines.
- Responses containing unsupported information.

#### AI Response Limitations

AI-generated responses are not guaranteed to be
accurate or complete.

The custom AI model includes educational guidelines
intended to improve response quality and encourage
responsible coursework assistance.

These guidelines do not guarantee that every
generated response will follow the intended behavior.

Each question is processed independently.

The application does not maintain conversational
history between AI requests.

Students should include relevant context when
requesting clarification or submitting follow-up
questions.

The configured generation limit of 512 tokens
may also result in incomplete responses to
complex questions.

#### Student Resolution

Students should:

- Verify information using approved course materials.
- Consult official technical documentation.
- Request clarification when necessary.
- Include relevant context in follow-up questions.
- Understand code examples before using them.
- Follow instructor academic integrity requirements.
- Report inaccurate or inappropriate responses.
- Avoid executing unfamiliar commands without
  understanding their purpose and potential effects.

AI-generated responses should not be treated as
authoritative technical instructions.

#### Command and Configuration Safety

Exercise additional caution when AI responses
recommend commands that may:

- Delete files or directories.
- Modify file permissions.
- Change system configuration.
- Modify network settings.
- Stop or remove application services.
- Remove Docker containers or volumes.
- Require administrative privileges.

Verify potentially destructive commands using
approved course materials or official documentation.

Consult the instructor before performing unfamiliar
or potentially destructive operations.

#### Confidential Information Protection

Students must not submit confidential information
to the application, including:

- Passwords.
- API keys.
- Discord bot tokens.
- Private environment configuration files.
- Personal or confidential student information.
- Sensitive institutional information.

The custom AI model is instructed not to request
confidential credentials.

If an AI response requests sensitive information,
do not provide it.

Report the response to the instructor.

Although AI inference is performed through Ollama,
Discord remains an external communication service.

#### Reporting Incorrect AI Responses

When reporting an incorrect or inappropriate
response, provide:

- Date and approximate time.
- Original question.
- AI-generated response.
- Description of the suspected problem.
- Expected behavior or correct information,
  when known.
- Relevant course materials or documentation.

Remove confidential information before sharing
screenshots, messages, or application logs.

#### Instructor Resolution

**Step 1 - Review the reported response**

Evaluate the original question and the generated
response.

Determine whether the response contains:

- Technical inaccuracies.
- Incomplete explanations.
- Inappropriate coursework assistance.
- Unsafe command recommendations.
- Requests for confidential information.
- Formatting problems.
- Content outside the intended educational scope.

**Step 2 - Verify technical accuracy**

Compare the response against:

- Approved course materials.
- Official technical documentation.
- Verified programming examples.
- Instructor knowledge and experience.

Provide corrected information to the student
when necessary.

**Step 3 - Review educational guidelines**

The custom AI model is instructed to:

- Explain technical concepts.
- Encourage independent problem-solving.
- Provide hints and step-by-step guidance.
- Avoid completing entire graded assignments.
- Explain why suggested solutions work.
- Acknowledge uncertainty.
- Warn about potentially destructive commands.
- Avoid requesting confidential credentials.
- Remain focused on computer technology topics.

Evaluate whether the reported response follows
these guidelines.

**Step 4 - Review response formatting**

The custom AI model is instructed to use
Discord-compatible Markdown.

Expected formatting includes:

- Short paragraphs.
- Bullet points.
- Inline code formatting.
- Properly closed fenced code blocks.
- Concise technical explanations.

Markdown tables are discouraged because Discord
does not render them as conventional tables.

**Step 5 - Evaluate the AI prompt configuration**

The custom AI model configuration is stored in:

```text
modelfiles/helpbot_modelfile.txt
```

Review the educational guidelines, response
formatting instructions, model parameters,
and example responses.

Determine whether approved prompt changes may
reduce recurring response quality problems.

An isolated inaccurate response does not
necessarily require a model configuration change.

**Step 6 - Apply approved corrective changes**

If the Modelfile is modified, recreate the
custom AI model:

```bash
docker compose exec project_ollama ollama create helpbot -f /modelfiles/helpbot_modelfile.txt
```

Verify the updated model configuration:

```bash
docker compose exec project_ollama ollama show --modelfile helpbot
```

For optional GPU deployments, use both Compose
configuration files consistently.

Coordinate model updates with the authorized
system administrator.

**Step 7 - Validate corrective changes**

Evaluate the updated model using representative
coursework questions.

Verify that corrective changes improve the
identified problem without introducing additional
response quality or application compatibility issues.

Perform direct Ollama testing and production
Discord integration testing when authorized.

**Step 8 - Document significant issues**

Record:

- The reported problem.
- The affected model configuration.
- The investigation results.
- Approved corrective changes.
- Validation results.
- Remaining limitations.

Update the appropriate project documentation
and knowledgebase articles when necessary.

#### Educational Response Validation

- [ ] Technical explanations are accurate.
- [ ] Responses encourage independent learning.
- [ ] Responses provide appropriate coursework guidance.
- [ ] Uncertainty is acknowledged when appropriate.
- [ ] Potentially destructive commands include warnings.
- [ ] Confidential credentials are not requested.
- [ ] Responses remain within the intended educational scope.
- [ ] Discord-compatible formatting is used.
- [ ] Corrective changes do not introduce new issues.
- [ ] Significant findings are documented.

#### Known Limitations

The application does not currently provide
automated technical fact-checking or instructor
approval of individual AI responses.

Prompt instructions reduce the likelihood of
undesirable responses but cannot guarantee
consistent compliance.

Instructor oversight and independent verification
remain necessary.

Final educational response quality testing of
the updated custom AI model remains pending.

#### Related Documentation

- Section 7.4 - Understanding AI Responses.
- Section 7.7 - Academic Integrity.
- Section 7.8 - Reporting Technical Issues.
- Section 8.7 - Managing Educational AI Usage.
- Section 9.5 - AI Model Not Found.
- Section 9.6 - Slow AI Responses.
- Section 8.2 of the deployment guide - AI Model Setup.
- Section 9.4 of the deployment guide - AI Integration Testing.

### 9.9 Escalating Unresolved Issues

**Category:** Troubleshooting

**Audience:** Students, Instructors, and System Administrators

If an issue cannot be resolved using the knowledgebase,
it should be reported through the designated support
process.

#### When to Escalate an Issue

Issues should be escalated when:

- Documented troubleshooting procedures are unsuccessful.
- The application remains unavailable.
- Application errors occur repeatedly.
- AI responses contain significant inaccuracies.
- Application security concerns are identified.
- Unauthorized channel access is suspected.
- Server performance problems affect normal operation.
- Corrective actions require administrative privileges.

#### Issue Reporting Procedure

1. Record the date and approximate time.
2. Describe the problem.
3. Record relevant error messages.
4. Document attempted troubleshooting steps.
5. Submit a support request through the designated
   support process.

Include sufficient information to allow the issue
to be investigated and reproduced when possible.

#### Student Responsibilities

Students should report unresolved issues to the
instructor or through the designated support process.

Students should not modify application configuration,
restart services, or perform administrative troubleshooting
without authorization.

#### Instructor Responsibilities

Instructors should:

- Review reported student issues.
- Determine whether the issue involves coursework,
  application behavior, or server operation.
- Provide educational clarification when appropriate.
- Refer unresolved technical issues to the designated
  system administrator.
- Communicate relevant resolution information to
  affected students.

#### System Administrator Responsibilities

System administrators should:

- Review reported technical issues.
- Investigate application and server logs.
- Verify application configuration.
- Evaluate available server resources.
- Determine the underlying cause when possible.
- Apply approved corrective actions.
- Verify application recovery.
- Document investigation and resolution results.

#### Support Request Template

```text
Issue Title:

Date and Time:

Reported By:

Affected Application Service:

Operating Mode (if known):

Discord Channel (if applicable):

Problem Description:

Expected Behavior:

Actual Behavior:

Relevant Error Messages:

Steps to Reproduce:

Troubleshooting Already Completed:

Additional Information:
```

Include only information relevant to the reported
issue.

#### Confidential Information Protection

Never include confidential credentials or sensitive
personal information in support requests.

Remove sensitive information from screenshots,
configuration examples, and application logs.

Do not include:

- Discord bot tokens.
- Passwords.
- API keys.
- Complete private `.env` files.
- Confidential student information.
- Sensitive institutional information.
- Unauthorized server configuration details.

#### Security Incident Escalation

Suspected security incidents should be reported
promptly to the designated system administrator.

Examples include:

- Exposed or compromised credentials.
- Suspected unauthorized application access.
- Unexpected application configuration changes.
- Unauthorized access to restricted Discord channels.
- Accidental disclosure of confidential information.

Follow the applicable institutional security
incident reporting procedures.

Preserve relevant evidence without unnecessarily
exposing confidential information.

Refer to Section 10.6 of the deployment guide for
security incident response procedures.

#### Resolution Documentation

Administrators should document resolved issues
and update the knowledgebase when appropriate.

Resolution records should include:

- Original problem description.
- Identified cause, when known.
- Affected application version.
- Corrective actions performed.
- Validation and recovery results.
- Remaining limitations.
- Recommended preventive actions.
- Related documentation updates.

Recurring issues should be evaluated to determine
whether application improvements or additional
knowledgebase articles are necessary.

#### Support Availability

The designated support process depends on the
deployment environment and institutional approval.

UVDesk publication and support ticket availability
must be confirmed before directing users to a
specific support portal.

#### Related Documentation

- Section 7.8 - Reporting Technical Issues.
- Section 8.6 - Monitoring Application Operation.
- Section 8.8 - Additional Administrative Resources.
- Section 10 - Knowledgebase Maintenance.
- Section 10.6 of the deployment guide -
  Security Incident Response.
- Section 10.7 of the deployment guide -
  Maintenance Documentation.
- Section 11.9 of the deployment guide -
  General Troubleshooting.

## 10. Knowledgebase Maintenance

### 10.1 Maintenance Responsibilities

The knowledgebase should be maintained by designated instructors, system administrators, or authorized support personnel.

| Role | Responsibility |
|---|---|
| Instructors | Review educational content and student support articles |
| System Administrators | Maintain installation, configuration, and troubleshooting articles |
| Developers | Document application changes and new functionality |
| Knowledgebase Administrators | Manage categories, articles, publication, and access permissions |
| Students | Report inaccurate information and unresolved technical issues |

### 10.2 Routine Maintenance Schedule

Routine knowledgebase maintenance helps ensure that
support articles remain accurate, relevant, accessible,
and consistent with the deployed application.

#### Recommended Maintenance Schedule

| Maintenance Task | Recommended Frequency |
|---|---|
| Review reported technical issues | Weekly |
| Review student support articles | Monthly |
| Review instructor support articles | Monthly |
| Review troubleshooting articles | Monthly |
| Verify documentation links | Monthly |
| Review article access permissions | Monthly |
| Review security and maintenance articles | Monthly |
| Verify published articles match repository documentation | Monthly |
| Review knowledgebase backup status | Monthly |
| Review backup and recovery procedures | Quarterly |
| Review knowledgebase organization | Each semester |
| Review academic integrity guidance | Each semester |
| Review educational AI response guidelines | Each semester |
| Update application configuration articles | After configuration changes |
| Update installation procedures | After deployment changes |
| Review affected articles | After application releases |
| Review AI-related articles | After model or prompt changes |
| Update troubleshooting articles | After significant issue resolution |
| Review affected security documentation | After security incidents |

#### Maintenance Priorities

Documentation updates should be prioritized according
to their impact on application operation, security,
and educational effectiveness.

Security-related inaccuracies and incorrect deployment
instructions should receive prompt attention.

Routine maintenance schedules should not delay
corrections to significant documentation errors.

#### Maintenance Recordkeeping

Knowledgebase administrators should record:

- Date of the maintenance activity.
- Person responsible for the review.
- Articles reviewed or modified.
- Problems identified.
- Corrective actions performed.
- Application version, when applicable.
- Publication status.
- Outstanding maintenance requirements.
- Next recommended review date.

Significant documentation changes should be recorded
in the project development log or appropriate
maintenance records.

#### Repository and UVDesk Consistency

Repository documentation should remain the primary
source for project knowledgebase content.

When UVDesk articles are published, administrators
should verify that published content remains consistent
with the corresponding repository documentation.

Publication status and article access permissions
should be reviewed by an authorized administrator.

#### Schedule Adjustments

The maintenance frequencies listed above are
recommendations.

Administrators may adjust the schedule according to:

- Application usage.
- Institutional requirements.
- Available administrative resources.
- Frequency of application updates.
- Reported technical issues.
- Security requirements.
- Academic semester schedules.

#### Related Documentation

- Section 10.1 - Maintenance Responsibilities.
- Section 10.3 - Article Update Procedures.
- Section 10.6 - Documentation Version Control.
- Section 10.7 - Knowledgebase Backup and Recovery.
- Section 10.8 - Continuous Improvement.
- Section 10.3 of the deployment guide -
  Routine Maintenance.
- Section 10.7 of the deployment guide -
  Maintenance Documentation.

### 10.3 Article Update Procedures

Existing knowledgebase articles should be updated
when application functionality, configuration,
deployment procedures, or support requirements change.

Repository documentation should remain the primary
source for knowledgebase content.

#### Article Update Workflow

When an existing article requires modification:

1. Identify the article requiring an update.
2. Review the existing article content.
3. Verify the updated technical information.
4. Identify other documentation affected by the change.
5. Update the corresponding repository documentation.
6. Review technical accuracy and formatting.
7. Verify that confidential information is not exposed.
8. Validate and review the repository changes.
9. Commit approved documentation changes.
10. Push approved changes to GitHub.
11. Update the corresponding UVDesk article when
    publication is authorized.
12. Review article formatting and access permissions.
13. Update the article's last modified date.
14. Publish the approved revised article.
15. Verify that the updated article displays correctly.
16. Record significant documentation changes.

#### Technical Accuracy Review

Before approving an article update, verify that:

- Application behavior matches the current source code.
- Configuration settings match the application requirements.
- Commands use the correct syntax.
- File paths and filenames are accurate.
- Docker service names are correct.
- Error messages match actual application behavior.
- Documentation references remain accurate.
- Known limitations are documented.
- Untested procedures are clearly identified.

Do not describe unverified functionality as
successfully tested.

#### Repository Documentation Validation

Review the knowledgebase changes:

```bash
git diff -- docs/uvdesk-knowledgebase.md
```

Check for whitespace errors:

```bash
git diff --check -- docs/uvdesk-knowledgebase.md
```

Review the current repository status:

```bash
git status --short
```

A successful whitespace check does not independently
verify technical accuracy or Markdown rendering.

Review the article content and rendered Markdown
before approving the changes.

Coordinate commits and repository updates with
the project development team.

#### Documentation Consistency

Review related project documentation when an
article is modified.

Relevant documentation may include:

- Project README.
- Deployment guide.
- Development log.
- Related knowledgebase articles.
- Application configuration examples.
- Automated testing documentation.

Historical project records should be preserved
rather than rewritten to reflect later changes.

#### UVDesk Publication Review

Before publishing an updated article, verify that:

- [ ] Technical information has been reviewed.
- [ ] Repository documentation is current.
- [ ] Required publication approval has been obtained.
- [ ] The article is assigned to the correct category.
- [ ] The intended audience is correct.
- [ ] Article access permissions are appropriate.
- [ ] Markdown and code examples display correctly.
- [ ] Documentation links are accessible.
- [ ] Confidential information has been removed.
- [ ] The article modification date is current.

After publication, verify the article using the
appropriate audience access permissions.

If UVDesk is unavailable or publication has not
been approved, retain the updated repository
documentation and record publication as pending.

#### Maintenance Records

Significant article updates should be recorded
in the appropriate maintenance documentation.

Include:

- Article title and section number.
- Date of the update.
- Person responsible for the update.
- Reason for the modification.
- Summary of changes.
- Application version or Git commit, when applicable.
- Validation results.
- Publication status.
- Outstanding issues or limitations.

#### Related Documentation

- Section 6.4 - Create Knowledgebase Articles.
- Section 10.2 - Routine Maintenance Schedule.
- Section 10.4 - Creating New Support Articles.
- Section 10.6 - Documentation Version Control.
- Section 10.8 - Continuous Improvement.
- Section 10.7 of the deployment guide -
  Maintenance Documentation.

### 10.4 Creating New Support Articles

New articles should be created when:

- New application features are introduced.
- Application configuration requirements change.
- Frequently reported issues are identified.
- Existing troubleshooting procedures are insufficient.
- Deployment procedures change.
- Instructors identify additional student support requirements.
- New security or maintenance requirements are identified.
- Recurring AI response quality issues require guidance.

#### Article Creation Procedure

1. Identify the need for a new support article.
2. Review existing articles to avoid duplicate content.
3. Determine the appropriate article category.
4. Identify the intended audience.
5. Verify the required technical information.
6. Create the article in the repository documentation.
7. Review technical accuracy and formatting.
8. Verify related documentation references.
9. Review confidentiality and access requirements.
10. Obtain approval when required.
11. Publish the article in UVDesk when authorized.
12. Verify article accessibility and formatting.
13. Record the article creation in the appropriate
    maintenance documentation.

#### Article Content Requirements

New articles should include, when applicable:

- A descriptive article title.
- The appropriate knowledgebase category.
- The intended audience.
- A description of the topic or problem.
- Relevant application configuration requirements.
- Clear instructions or troubleshooting procedures.
- Expected application behavior.
- Applicable warnings and known limitations.
- Related documentation references.

Article content should distinguish verified application
behavior from expected behavior and pending validation.

#### Article Organization and Publication

New articles should follow the article organization
standards defined in Section 5.2.

Article visibility and access permissions should
follow the recommendations in Section 5.3.

Follow the article creation procedures defined
in Section 6.4 when publishing content in UVDesk.

Repository documentation should remain the primary
source for knowledgebase content.

If UVDesk publication is unavailable or has not
been approved, retain the article in the repository
and record its publication status as pending.

#### Related Documentation

- Section 5.1 - Knowledgebase Categories.
- Section 5.2 - Article Organization.
- Section 5.3 - Article Visibility.
- Section 6.4 - Create Knowledgebase Articles.
- Section 10.3 - Article Update Procedures.
- Section 10.6 - Documentation Version Control.
- Section 10.8 - Continuous Improvement.

### 10.5 Retiring Outdated Articles

Articles that are no longer applicable should be
reviewed before removal from active use.

Where supported, outdated articles should be archived
or unpublished rather than permanently deleted.

#### Article Retirement Criteria

An article may require retirement when:

- The documented application feature is removed.
- Configuration requirements are no longer applicable.
- Deployment procedures have been replaced.
- Troubleshooting instructions are no longer accurate.
- Another article provides equivalent information.
- The documented technology is no longer supported.
- The article contains obsolete educational guidance.

An outdated article should be updated rather than
retired when its subject remains relevant.

#### Article Retirement Procedure

1. Identify the outdated article.
2. Review its content and determine whether it
   should be updated, replaced, or retired.
3. Identify related documentation references.
4. Identify a replacement article when applicable.
5. Obtain approval when required.
6. Archive or unpublish the outdated article
   in UVDesk where supported.
7. Update the corresponding repository documentation.
8. Update references to the retired article.
9. Verify that related documentation does not
   contain broken links.
10. Record the retirement decision and reason.

#### Historical Documentation Preservation

Retired articles may contain information relevant
to earlier application versions.

Preserve historical documentation through Git
version control and approved archival procedures.

Historical instructions should be clearly identified
as outdated when retained for reference.

Outdated instructions should not be presented as
current installation, configuration, or troubleshooting
procedures.

Permanent article deletion should be performed only
when authorized and consistent with applicable
retention and security requirements.

Confidential information must not be retained in
historical articles solely for archival purposes.

#### Retirement Records

Record the following information when retiring
an article:

- Article title and section number.
- Retirement date.
- Reason for retirement.
- Person responsible for the review.
- Affected application version, when applicable.
- Replacement article, when available.
- Updated documentation references.
- Archive or publication status.
- Approval information, when applicable.

#### Retirement Validation

- [ ] The article has been reviewed.
- [ ] Retirement is appropriate instead of revision.
- [ ] Replacement documentation is available when needed.
- [ ] Historical information has been preserved appropriately.
- [ ] Related documentation references have been updated.
- [ ] Documentation links remain functional.
- [ ] Outdated instructions are no longer presented as current.
- [ ] The retirement decision has been documented.

#### Related Documentation

- Section 10.1 - Maintenance Responsibilities.
- Section 10.3 - Article Update Procedures.
- Section 10.4 - Creating New Support Articles.
- Section 10.6 - Documentation Version Control.
- Section 10.7 - Knowledgebase Backup and Recovery.
- Section 10.8 - Continuous Improvement.

### 10.6 Documentation Version Control

The project's GitHub repository serves as the
version-controlled source for knowledgebase
documentation.

Git version control provides a documented history
of changes and supports collaboration, review,
and recovery of previous documentation versions.

#### Documentation Version Control Requirements

Significant documentation changes should include:

- A descriptive Git commit message.
- An updated development log entry when appropriate.
- Updated references to related project documentation.
- Verification that corresponding UVDesk articles
  reflect the latest approved information.

#### Reviewing Documentation Changes

Display the current repository status:

```bash
git status --short
```

Display changes to the knowledgebase:

```bash
git diff -- docs/uvdesk-knowledgebase.md
```

Check for whitespace errors:

```bash
git diff --check -- docs/uvdesk-knowledgebase.md
```

Review staged documentation changes:

```bash
git diff --cached -- docs/uvdesk-knowledgebase.md
```

Review staged changes for whitespace errors:

```bash
git diff --cached --check
```

Review technical accuracy and Markdown formatting
before committing documentation changes.

#### Documentation Commit Guidelines

Documentation commits should:

- Include related and reviewed changes.
- Use clear and descriptive commit messages.
- Avoid unrelated application modifications.
- Exclude confidential information.
- Preserve historical project records.
- Identify significant documentation corrections.

Examples of descriptive commit messages include:

```text
Update UVDesk knowledgebase troubleshooting articles
```

```text
Improve knowledgebase maintenance procedures
```

```text
Correct application configuration documentation
```

Coordinate commits, branch merges, and repository
updates with the project development team.

#### Reviewing Documentation History

Display the knowledgebase commit history:

```bash
git log --oneline -- docs/uvdesk-knowledgebase.md
```

Display detailed documentation change history:

```bash
git log -p -- docs/uvdesk-knowledgebase.md
```

Display the current application commit identifier:

```bash
git rev-parse --short HEAD
```

The commit identifier may be recorded in maintenance
records to associate documentation with a specific
application version.

Uncommitted changes are not represented by the
current commit identifier.

#### Documentation Recovery

Previous committed documentation versions may be
reviewed through Git history.

Administrators should review historical content
before restoring an earlier documentation version.

Recovery procedures should:

- Preserve current uncommitted work.
- Identify the required historical version.
- Review the proposed restoration.
- Verify compatibility with the current application.
- Obtain approval when required.
- Record the restoration and its purpose.

Avoid destructive Git operations that may remove
uncommitted changes or rewrite shared repository history.

#### Repository and UVDesk Consistency

Repository documentation should remain the primary
source for knowledgebase content.

When articles are published in UVDesk, administrators
should verify that:

- Published content matches approved repository content.
- Article categories and access permissions are correct.
- Documentation links remain accessible.
- Formatting and command examples display correctly.
- Publication and modification dates are accurate.
- Outdated instructions are corrected or retired.

Record the associated Git commit identifier in
maintenance records when practical.

If UVDesk publication is unavailable, retain the
approved repository documentation and record
publication as pending.

#### Confidential Information Protection

Never commit confidential information to the
project repository.

Examples include:

- Discord bot tokens.
- Passwords.
- API keys.
- Private `.env` configuration files.
- Confidential student information.
- Sensitive institutional information.

Removing confidential information from the current
document does not automatically remove it from
previous Git commits.

Suspected credential exposure must be reported
and addressed using approved security incident
response procedures.

#### Version Control Validation

- [ ] Documentation changes have been reviewed.
- [ ] Whitespace validation has passed.
- [ ] Markdown formatting has been reviewed.
- [ ] Commit messages are descriptive.
- [ ] Confidential information is excluded.
- [ ] Related documentation references are accurate.
- [ ] Significant changes are documented.
- [ ] Repository updates have been approved.
- [ ] UVDesk publication status has been recorded.

#### Related Documentation

- Section 10.3 - Article Update Procedures.
- Section 10.4 - Creating New Support Articles.
- Section 10.5 - Retiring Outdated Articles.
- Section 10.7 - Knowledgebase Backup and Recovery.
- Section 10.6 of the deployment guide -
  Security Incident Response.
- Section 10.7 of the deployment guide -
  Maintenance Documentation.

### 10.7 Knowledgebase Backup and Recovery

Maintain backups of knowledgebase content using
the organization's approved backup procedures.

Backup and recovery procedures help protect
documentation against accidental deletion,
configuration errors, system failures, and
other unexpected events.

#### Repository Documentation Backups

The project's GitHub repository provides a
recoverable copy of committed and pushed
Markdown documentation.

Important documentation includes:

- Project README.
- Deployment guide.
- Development log.
- UVDesk knowledgebase.
- Project proposal.
- Meeting minutes.

Git version control provides access to previous
committed documentation versions.

However, GitHub does not automatically protect
uncommitted changes or local commits that have
not been pushed to the remote repository.

Maintain separate approved backups of important
local development work when necessary.

#### Repository Backup Verification

Display the current repository status:

```bash
git status --short
```

Display the current branch and tracking status:

```bash
git branch -vv
```

Display recent commit history:

```bash
git log --oneline -5
```

Verify that approved documentation changes have
been committed and pushed to the intended
remote repository.

Repository updates should be coordinated with
the project development team.

#### UVDesk Backup Requirements

Repository Markdown documentation does not
provide a complete backup of a deployed
UVDesk installation.

Separate backups may be required for:

- Knowledgebase article content.
- Article categories.
- Article metadata.
- Publication status.
- Access permissions.
- User and administrator configuration.
- Database content.
- Uploaded attachments.
- Application configuration.
- Other deployment-specific information.

The responsible system administrator should
determine the appropriate backup procedures
for the deployed UVDesk environment.

#### Backup Security

Knowledgebase backups should be:

- Stored in approved backup locations.
- Protected against unauthorized access.
- Encrypted when containing sensitive information.
- Maintained according to applicable retention policies.
- Protected against accidental modification or deletion.
- Periodically reviewed for completeness.

Private configuration files and credentials
must not be committed to the project repository.

Sensitive configuration backups should be
maintained separately using approved secure
storage procedures.

#### Recommended Backup Schedule

| Backup Activity | Recommended Frequency |
|---|---|
| Repository documentation | After approved documentation changes |
| Local development work | During significant development activities |
| UVDesk database and configuration | According to approved backup policies |
| UVDesk backup verification | Monthly |
| Recovery procedure review | Quarterly |
| Additional backup | Before significant updates or maintenance |

Backup frequencies should be adjusted according
to institutional requirements, application usage,
and available administrative resources.

#### Knowledgebase Recovery Procedure

If knowledgebase content becomes unavailable:

1. Identify the affected documentation or service.
2. Determine the cause and extent of the problem.
3. Preserve existing recoverable information.
4. Identify the appropriate backup or Git revision.
5. Verify backup integrity and completeness.
6. Obtain recovery approval when required.
7. Restore the required documentation or configuration.
8. Verify technical accuracy and formatting.
9. Verify article categories and access permissions.
10. Verify related documentation links.
11. Document the recovery results.

Recovery procedures should avoid overwriting
current documentation or configuration without
first preserving existing recoverable information.

#### Repository Documentation Recovery

Previous committed knowledgebase versions may
be identified using:

```bash
git log --oneline -- docs/uvdesk-knowledgebase.md
```

Review the required historical version before
restoring documentation.

Verify that recovered documentation remains
compatible with the currently deployed application.

Coordinate restoration and repository updates
with the project development team.

#### UVDesk Recovery

UVDesk recovery procedures depend on the
installed version, hosting environment,
database configuration, and backup method.

The responsible system administrator should
follow the approved recovery procedures for
the deployed environment.

Where practical, test recovery procedures in
an isolated environment before restoring
production services.

Verify that restored articles, categories,
metadata, attachments, and access permissions
function as intended.

#### Backup and Recovery Validation

- [ ] Repository documentation backups are available.
- [ ] Approved documentation changes are committed.
- [ ] Approved commits are available remotely.
- [ ] Important uncommitted work is protected.
- [ ] UVDesk-specific backup requirements are identified.
- [ ] Backup storage is appropriately secured.
- [ ] Backup integrity has been verified.
- [ ] Recovery procedures are documented.
- [ ] Recovery testing has been completed.
- [ ] Restored documentation is accurate.
- [ ] Restored access permissions are appropriate.
- [ ] Backup and recovery results are documented.

#### Known Limitations

The project repository provides version-controlled
Markdown documentation but does not provide an
automated UVDesk backup or recovery system.

UVDesk-specific backup procedures must be
established and verified by the responsible
system administrator.

Live UVDesk backup and recovery validation
remains pending.

#### Related Documentation

- Section 10.1 - Maintenance Responsibilities.
- Section 10.2 - Routine Maintenance Schedule.
- Section 10.5 - Retiring Outdated Articles.
- Section 10.6 - Documentation Version Control.
- Section 10.4 of the deployment guide -
  Configuration Backup and Recovery.
- Section 10.7 of the deployment guide -
  Maintenance Documentation.

### 10.8 Continuous Improvement

Knowledgebase content should be improved based on:

- Student feedback.
- Instructor recommendations.
- Frequently reported technical issues.
- Application testing results.
- Changes to application functionality.
- Security and maintenance requirements.

The knowledgebase should remain accurate, accessible, and consistent with the current application version.

## 11. Knowledgebase Validation

### 11.1 Documentation Validation Checklist

Before approving or publishing the knowledgebase,
verify that the documentation is complete, technically
accurate, consistent, and appropriate for its intended
audience.

#### Knowledgebase Content Validation

- [ ] All required knowledgebase categories are documented.
- [ ] Student support articles are complete.
- [ ] Instructor support articles are complete.
- [ ] Troubleshooting articles are complete.
- [ ] Maintenance procedures are documented.
- [ ] Article categories and intended audiences are appropriate.
- [ ] Article organization standards are followed.
- [ ] Outstanding development tasks are identified.

#### Technical Accuracy Validation

- [ ] Technical information matches the current application.
- [ ] Example commands and configuration settings are accurate.
- [ ] Environment variable names and defaults are correct.
- [ ] Docker service names and file paths are accurate.
- [ ] Application error messages match the source code.
- [ ] Test and production mode behavior is documented accurately.
- [ ] Request cooldown and concurrency behavior is accurate.
- [ ] AI model installation and creation procedures are accurate.
- [ ] Security requirements and known limitations are documented.
- [ ] Verified functionality is distinguished from pending testing.

#### Documentation Structure and Formatting

- [ ] Section numbering is complete and sequential.
- [ ] Subsection numbering is complete and sequential.
- [ ] Markdown headings are consistent.
- [ ] Fenced code blocks are properly closed.
- [ ] Tables display correctly in repository Markdown.
- [ ] Documentation links are functional.
- [ ] Internal section references are accurate.
- [ ] Whitespace validation has passed.
- [ ] Rendered Markdown has been reviewed.

#### Security and Confidentiality Validation

- [ ] No confidential credentials are included.
- [ ] Private environment configuration files are not exposed.
- [ ] Configuration examples use appropriate placeholders.
- [ ] Potentially destructive commands include warnings.
- [ ] Administrative procedures identify authorization requirements.
- [ ] Student and institutional information is protected.
- [ ] Credential protection procedures are documented.

#### Project Documentation Consistency

Verify that the knowledgebase is consistent with:

- Project README.
- Deployment guide.
- Development log.
- Application source code.
- Environment configuration example.
- Docker configuration files.
- AI model configuration.
- Automated testing results.

Historical project documents should be preserved
and distinguished from current application instructions.

#### Repository Validation Commands

Review knowledgebase changes:

```bash
git diff -- docs/uvdesk-knowledgebase.md
```

Check for whitespace errors:

```bash
git diff --check -- docs/uvdesk-knowledgebase.md
```

Review the current repository status:

```bash
git status --short
```

A successful whitespace check does not independently
verify technical accuracy, documentation completeness,
or Markdown rendering.

Complete the remaining documentation review before
approving repository changes.

#### Validation Recordkeeping

Record the following information when completing
the documentation review:

- Validation date.
- Person responsible for the review.
- Application version or Git commit identifier.
- Documentation reviewed.
- Validation results.
- Corrections performed.
- Outstanding issues.
- Approval status.
- UVDesk publication status.

Checklist items should be marked complete only
after the corresponding validation has been performed.

Repository documentation validation does not
independently confirm successful UVDesk deployment.

Refer to Section 11.2 for UVDesk deployment
validation requirements.

### 11.2 UVDesk Deployment Validation Checklist

After configuring the knowledgebase in UVDesk,
complete the following validation requirements.

UVDesk deployment validation must be performed
separately from repository documentation validation.

#### Deployment and Administrative Access

- [ ] Required deployment approval has been obtained.
- [ ] The UVDesk installation is available.
- [ ] Administrative access is available.
- [ ] Authorized administrators have appropriate permissions.
- [ ] The intended knowledgebase audience has been identified.

#### Knowledgebase Content Validation

- [ ] Required knowledgebase categories have been created.
- [ ] Student support articles have been published.
- [ ] Instructor support articles have been configured.
- [ ] Troubleshooting articles have been published.
- [ ] Security and maintenance articles have been configured.
- [ ] Published content matches approved repository documentation.
- [ ] Articles are assigned to the appropriate categories.
- [ ] Article modification dates are accurate.

#### Formatting and Accessibility Validation

- [ ] Article formatting displays correctly.
- [ ] Code examples display correctly.
- [ ] Tables and lists display correctly.
- [ ] Search functionality returns relevant articles.
- [ ] Documentation links are functional.
- [ ] Relative repository links have been replaced where necessary.
- [ ] Articles are accessible to their intended audience.
- [ ] Knowledgebase navigation functions correctly.

#### Security and Access Validation

- [ ] Student access permissions are correct.
- [ ] Administrative information is appropriately restricted.
- [ ] Instructor-only articles have appropriate access permissions.
- [ ] Unauthorized users cannot access restricted articles.
- [ ] Confidential credentials are not exposed.
- [ ] Sensitive institutional information is protected.
- [ ] Article visibility has been tested using appropriate user roles.

#### Maintenance and Recovery Validation

- [ ] Maintenance responsibilities have been assigned.
- [ ] A maintenance schedule has been established.
- [ ] Article update procedures are documented.
- [ ] Backup and recovery procedures have been established.
- [ ] Backup storage is appropriately secured.
- [ ] Backup integrity has been verified.
- [ ] Recovery procedures have been tested.
- [ ] Support and escalation procedures have been established.

#### Deployment Validation Records

Record the following information:

- Validation date.
- Person responsible for validation.
- UVDesk version, when available.
- Deployment environment.
- Associated repository commit identifier.
- Articles and categories reviewed.
- Access permission testing results.
- Backup and recovery testing results.
- Problems identified.
- Corrective actions performed.
- Outstanding validation requirements.
- Deployment approval status.

#### Validation Status Requirements

Checklist items should be marked complete only
after the corresponding validation has been performed.

Completed repository documentation does not
independently confirm that articles have been
published or configured successfully in UVDesk.

If UVDesk access or deployment approval is
unavailable, record the affected validation
requirements as pending.

UVDesk is a supplementary support resource
and is not required for normal Discord bot
or Ollama operation.

#### Related Documentation

- Section 5 - Knowledgebase Organization.
- Section 6 - UVDesk Knowledgebase Setup.
- Section 10.1 - Maintenance Responsibilities.
- Section 10.3 - Article Update Procedures.
- Section 10.6 - Documentation Version Control.
- Section 10.7 - Knowledgebase Backup and Recovery.
- Section 11.1 - Documentation Validation Checklist.
- Section 11.3 - Current Validation Status.

### 11.3 Current Validation Status

**Validation Date:** December 5, 2026

The following tables summarize the current application,
documentation, and UVDesk deployment validation status.

#### Status Definitions

| Status | Definition |
|---|---|
| Documented | Procedures or requirements have been documented. |
| Updated | Existing documentation has been revised. |
| Passed | The specified automated validation completed successfully. |
| Previously Verified | Functionality was verified during an earlier development stage. |
| Pending Review | Final review or approval has not been completed. |
| Pending Validation | Additional testing is required. |
| Pending Confirmation | Required access, availability, or approval has not been confirmed. |

#### Knowledgebase Documentation Status

| Validation Area | Status |
|---|---|
| Knowledgebase organization | Updated |
| UVDesk setup procedures | Updated |
| Student support articles | Updated |
| Instructor support articles | Updated |
| Troubleshooting articles | Updated |
| Maintenance procedures | Updated |
| Documentation validation requirements | Updated |
| Documentation whitespace validation | Passed for reviewed subsections |
| Final documentation consistency review | Pending Review |
| Final Markdown rendering review | Pending Review |
| Repository documentation approval | Pending Review |

#### Automated Application Testing

The latest application regression testing produced
the following results:

| Validation Area | Result | Status |
|---|---|---|
| Discord bot automated checks | 68 passed | Passed |
| Ollama client unit tests | 12 passed | Passed |
| Total automated checks | 80 passed | Passed |
| Python syntax validation | No errors | Passed |
| Python dependency validation | No broken requirements | Passed |

Automated testing validates application logic using
controlled test conditions and mocked dependencies.

These results do not independently confirm successful
Docker deployment, live Discord operation, or AI
response quality.

#### Live Application Validation

| Validation Area | Status |
|---|---|
| Discord bot connectivity | Previously Verified |
| Discord command processing | Previously Verified |
| Built-in bot responses | Previously Verified |
| Test mode functionality | Previously Verified |
| Production AI responses | Previously Verified on an earlier version |
| Authorized channel restrictions | Previously Verified |
| Unauthorized channel rejection | Previously Verified |
| Updated Docker configuration | Pending Validation |
| Updated container security configuration | Pending Validation |
| Updated custom AI model | Pending Validation |
| Final production AI functionality | Pending Validation |
| Final live request cooldown testing | Pending Validation |
| Final live concurrent request testing | Pending Validation |
| Final AI failure recovery testing | Pending Validation |
| Final educational response quality testing | Pending Validation |
| Clean installation testing | Pending Validation |
| Production performance evaluation | Pending Validation |

Previously verified functionality must be evaluated
again against the final application configuration
when applicable.

#### UVDesk Deployment Validation

| Validation Area | Status |
|---|---|
| UVDesk deployment approval | Pending Confirmation |
| UVDesk administrative access | Pending Confirmation |
| UVDesk category creation | Pending Validation |
| Student support article publication | Pending Validation |
| Instructor support article publication | Pending Validation |
| Troubleshooting article publication | Pending Validation |
| Security and maintenance article configuration | Pending Validation |
| Knowledgebase access permissions | Pending Validation |
| Knowledgebase search functionality | Pending Validation |
| Published article formatting | Pending Validation |
| Published documentation links | Pending Validation |
| Repository and UVDesk content consistency | Pending Validation |
| Maintenance responsibility assignments | Pending Confirmation |
| UVDesk backup and recovery procedures | Pending Validation |

#### Current Deployment Limitations

The final Docker configuration has not yet been
validated on the designated hosting system.

Docker runtime validation requires access to an
appropriately configured Docker environment.

The updated custom AI model requires recreation
and live response testing.

UVDesk administrative access, article publication,
and knowledgebase operation have not been confirmed.

The repository-based knowledgebase remains available
as project documentation independently of UVDesk.

UVDesk is not required for normal Discord bot
or Ollama operation.

#### Outstanding Validation Requirements

Before final deployment approval:

- [ ] Complete the final knowledgebase documentation review.
- [ ] Verify documentation consistency and Markdown formatting.
- [ ] Repeat automated application regression testing.
- [ ] Validate the final Docker configuration.
- [ ] Verify container startup and security settings.
- [ ] Recreate and validate the updated custom AI model.
- [ ] Complete final live Discord integration testing.
- [ ] Verify production request management behavior.
- [ ] Verify AI failure handling and recovery.
- [ ] Evaluate educational response quality.
- [ ] Complete clean installation testing.
- [ ] Confirm UVDesk administrative access.
- [ ] Publish approved knowledgebase articles when authorized.
- [ ] Complete applicable UVDesk deployment validation.
- [ ] Record final validation results and approval status.

#### Related Documentation

- Section 11.1 - Documentation Validation Checklist.
- Section 11.2 - UVDesk Deployment Validation Checklist.
- Section 11.4 - Acceptance Criteria.
- Section 9 of the deployment guide - Application Testing.
- Section 10 of the deployment guide - Security and Maintenance.
- Project README - Automated Testing.
- Project README - Outstanding Deployment Validation.
- Project Development Log.

### 11.4 Acceptance Criteria

Knowledgebase acceptance should distinguish between
repository documentation readiness and operational
readiness within UVDesk.

#### Repository Documentation Acceptance

The repository-based knowledgebase will be considered
ready for approval when:

- All required support articles have been reviewed.
- Articles accurately reflect the application's functionality.
- Documentation categories and intended audiences are appropriate.
- Configuration examples and technical instructions are accurate.
- Troubleshooting procedures are consistent with application behavior.
- Documentation structure and Markdown formatting have been verified.
- Related documentation links and references are accurate.
- Confidential information has been excluded.
- Known limitations and outstanding validation requirements are documented.
- All applicable documentation validation checklist items have been completed.
- Documentation changes have been approved.

#### UVDesk Operational Acceptance

The knowledgebase will be considered ready for
operational use within UVDesk when:

- All required support articles have been reviewed and approved.
- Articles accurately reflect the application's functionality.
- Students can locate and access relevant support information.
- Administrative information is appropriately protected.
- Search functionality and documentation links operate correctly.
- Maintenance responsibilities have been established.
- All applicable validation checklist items have been completed.
- Published articles match approved repository documentation.
- Article categories and access permissions have been verified.
- Backup and recovery procedures have been established and validated.
- Required operational approval has been obtained.

#### Application Deployment Acceptance

Application deployment acceptance is evaluated
separately from knowledgebase acceptance.

Application deployment validation includes:

- Automated application regression testing.
- Docker configuration and container startup validation.
- Container security configuration verification.
- Custom AI model creation and validation.
- Live Discord integration testing.
- Production channel restriction testing.
- Request cooldown and concurrency testing.
- AI failure handling and recovery testing.
- Educational response quality evaluation.
- Clean installation testing.

Refer to Section 9 of the deployment guide for
application testing and validation requirements.

UVDesk is a supplementary support resource and
is not required for normal Discord bot or
Ollama operation.

#### Outstanding Validation Requirements

Incomplete validation requirements must be
documented before final approval.

Outstanding requirements should identify:

- The validation requirement.
- The reason validation remains incomplete.
- Required access or resources.
- The responsible person or role, when assigned.
- Planned corrective actions or testing.
- Current validation status.

Pending validation must not be represented
as successfully completed testing.

Any acceptance exceptions should be documented
and approved by the appropriate authority.

#### Acceptance Records

Record the following information when completing
the acceptance review:

- Acceptance review date.
- Person responsible for the review.
- Application version or Git commit identifier.
- Documentation validation results.
- UVDesk deployment validation results, when applicable.
- Outstanding requirements and known limitations.
- Approved exceptions, when applicable.
- Final acceptance decision.
- Approval information.

Repository documentation approval does not
independently establish UVDesk operational
readiness or application deployment readiness.

#### Related Documentation

- Section 11.1 - Documentation Validation Checklist.
- Section 11.2 - UVDesk Deployment Validation Checklist.
- Section 11.3 - Current Validation Status.
- Section 9 of the deployment guide - Application Testing.
- Section 10 of the deployment guide - Security and Maintenance.

### 11.5 Conclusion

The CPT Discord Help Bot knowledgebase provides a
structured support resource for students, instructors,
and system administrators.

The knowledgebase documents application functionality,
configuration requirements, deployment procedures,
troubleshooting instructions, security considerations,
and ongoing maintenance responsibilities.

The project's GitHub repository maintains a
version-controlled copy of the knowledgebase
documentation.

Repository-based documentation remains available
independently of UVDesk and serves as the primary
source for knowledgebase content.

Application development and automated testing have
demonstrated successful results, including:

- 68 Discord bot automated checks.
- 12 Ollama client unit tests.
- Successful Python syntax validation.
- Successful Python dependency validation.

A total of 80 automated checks passed during the
latest recorded application regression testing.

These results do not independently establish
successful final Docker deployment, live AI
response quality, or UVDesk operational readiness.

Final application deployment validation remains
necessary to verify the updated Docker configuration,
container security settings, custom AI model,
and live Discord integration.

Final UVDesk implementation, publication, and
validation require access to the intended UVDesk
installation and authorization from the responsible
administrator.

UVDesk serves as a supplementary support resource
and is not required for normal Discord bot or
Ollama operation.

Ongoing knowledgebase maintenance should ensure that
support articles remain accurate, accessible,
secure, and consistent with application functionality.

Future improvements should incorporate student
feedback, instructor recommendations, application
testing results, and identified support requirements.

The knowledgebase is intended to support effective
application use, responsible educational AI usage,
and long-term project maintainability.
