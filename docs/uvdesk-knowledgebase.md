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

The knowledgebase will contain support articles covering the following topics:

- Getting started with the CPT Discord Help Bot.
- Submitting questions using Discord.
- Understanding AI-generated responses.
- Request cooldowns and concurrent request limits.
- Authorized Discord channels.
- Common errors and troubleshooting.
- Application installation and configuration.
- Security and maintenance.
- Reporting technical issues.

The knowledgebase supplements the existing project README, deployment guide, and development log.

The UVDesk knowledgebase is intended as a support documentation resource and is not required for the Discord bot's runtime operation.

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
5. Enter the article content.
6. Add relevant search keywords or tags where supported.
7. Configure the appropriate visibility settings.
8. Save the article.
9. Review the article for accuracy and formatting.
10. Publish the article after completing the review.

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

To submit a question, enter `!ask` followed by your question.

Example questions:

```text
!ask What is a Python function?
```

```text
!ask How does a Linux file permission work?
```

```text
!ask What is the difference between a list and a tuple?
```

Provide sufficient detail when asking questions to help the AI generate relevant responses.

Wait for the bot to finish processing before submitting another question.

### 7.4 Understanding AI-Generated Responses

**Category:** Student Support

**Audience:** Students

AI-generated responses are intended to provide educational guidance and explanations.

Students should:

- Review responses carefully.
- Verify technical information using course materials.
- Test suggested commands in authorized coursework environments.
- Ask follow-up questions when additional clarification is needed.
- Contact the instructor when information appears incorrect.

AI-generated responses may contain inaccurate or incomplete information.

### 7.5 Understanding Request Cooldowns

**Category:** Student Support

**Audience:** Students

The bot uses a per-user request cooldown to prevent excessive requests.

The default cooldown is 10 seconds, although instructors may adjust this setting.

If a question is submitted before the cooldown expires, the bot will display a message similar to:

```text
Please wait 9.4 seconds before asking another question.
```

Wait for the indicated time before submitting another question.

### 7.6 Understanding AI Busy Messages

**Category:** Student Support

**Audience:** Students

The bot limits simultaneous AI requests to protect server resources and maintain application stability.

If the AI server is processing the maximum number of requests, the bot may respond:

```text
The AI is currently busy. Please try again shortly.
```

If a previous request from the same student is still processing, the bot may respond:

```text
You already have an AI request in progress.
```

Wait for the existing request to complete before submitting another question.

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

When reporting a technical issue, provide the following information:

- Date and approximate time of the issue.
- Discord channel where the issue occurred.
- Description of the problem.
- Command or question submitted, excluding sensitive information.
- Error message received.
- Steps already taken to resolve the issue.

Report unresolved issues through the instructor's designated support process.

Never include passwords, authentication tokens, or other confidential information in a support request.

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

#### Local Response Behavior

- Responses are generated directly by the bot.
- An Ollama connection is not required.
- Responses remain available when the AI is busy.
- Capitalization and trailing punctuation are supported.
- Student request cooldowns remain active.
- Production channel restrictions remain active.

Students can use the `!ask help` command to display instructions
and examples of supported questions.

Normal coursework questions continue through the bot's standard
question-processing system.

## 8. Instructor Support Articles

The following articles are intended for instructors and authorized system administrators responsible for managing the CPT Discord Help Bot.

### 8.1 Configuring Discord Bot Permissions

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

The Discord bot requires the following permissions:

| Permission | Requirement |
|---|---|
| View Channels | Required |
| Send Messages | Required |
| Read Message History | Optional |
| Administrator | Not required |

Message Content Intent must also be enabled through the Discord Developer Portal.

Review bot permissions periodically to ensure that the application has only the permissions necessary for operation.

Refer to Section 4 of the deployment guide for detailed configuration instructions.

### 8.2 Managing Authorized Discord Channels

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

The application restricts production AI requests to designated Discord channels.

To add or remove authorized channels:

1. Enable Developer Mode in Discord.
2. Obtain the channel IDs for the intended channels.
3. Open the private `.env` configuration file.
4. Update the `ALLOWED_CHANNEL_IDS` variable.
5. Save the configuration.
6. Restart the application.
7. Verify that authorized channels function correctly.

Example configuration:

```env
ALLOWED_CHANNEL_IDS=1234567890123456789,9876543210987654321
```

Replace the example values with actual Discord channel IDs.

When production mode is enabled, requests from unauthorized channels are silently ignored.

### 8.3 Configuring Application Settings

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

Application settings are managed through the private `.env` file.

| Setting | Purpose |
|---|---|
| `DISCORD_TOKEN` | Authenticates the application with Discord |
| `TEST_MODE` | Enables or disables application testing mode |
| `OLLAMA_HOST` | Specifies the Ollama server address |
| `OLLAMA_MODEL` | Specifies the AI model |
| `REQUEST_COOLDOWN` | Controls individual request frequency |
| `MAX_CONCURRENT_REQUESTS` | Controls simultaneous AI requests |
| `ALLOWED_CHANNEL_IDS` | Identifies authorized Discord channels |

Restart the application after modifying configuration settings.

Refer to Section 6 of the deployment guide for additional information.

### 8.4 Managing AI Request Limits

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

The application includes request management features to protect AI server resources.

Default configuration:

```env
REQUEST_COOLDOWN=10
MAX_CONCURRENT_REQUESTS=1
```

The request cooldown controls how frequently individual students can submit accepted questions.

The concurrent request limit controls how many AI requests can be processed simultaneously.

Instructors should evaluate server performance before increasing request limits.

Consider the following factors:

- Number of students using the application.
- Available CPU, GPU, and memory resources.
- AI model response times.
- Frequency of AI busy messages.
- Overall application stability.

### 8.5 Managing Testing and Production Modes

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

Testing mode allows Discord functionality to be verified without requiring a running Ollama server.

Enable testing mode:

```env
TEST_MODE=true
```

Enable production mode:

```env
TEST_MODE=false
```

Production mode requires a functioning Ollama server, an installed AI model, and valid authorized Discord channel IDs.

Testing mode bypasses channel restrictions and concurrent AI request protection.

Restart the application after changing modes.

### 8.6 Monitoring Application Operation

**Category:** Instructor Support

**Audience:** Instructors and System Administrators

Instructors should periodically verify the following:

- The Discord bot is online.
- Student questions are being processed.
- AI responses are educational and relevant.
- Request cooldowns are functioning.
- Concurrent request limits are functioning.
- Unauthorized channels are restricted.
- Application logs do not contain unresolved errors.
- AI server resources remain within acceptable operating limits.

Report significant issues to the designated system administrator.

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

The following project documents provide additional administrative and technical information:

- [Project README](../README.md)
- [Deployment Guide](deployment-guide.md)
- [Development Log](development-log.md)

When transferring these articles into UVDesk, replace relative GitHub documentation links with appropriate accessible URLs.

Administrative documentation must not expose confidential credentials or sensitive server configuration information.

## 9. Troubleshooting Articles

The following articles provide solutions to common problems encountered when using or maintaining the CPT Discord Help Bot.

### 9.1 Bot Is Offline

**Category:** Troubleshooting

**Audience:** Students and Instructors

**Problem:** The Discord bot appears offline.

**Possible causes:**

- The Python application is not running.
- The hosting system is unavailable.
- The application has lost its connection to Discord.
- The Discord bot token is invalid.

**Student resolution:**

- Verify that the bot appears offline.
- Notify the instructor if the issue continues.

**Administrator resolution:**

- Verify that the application is running.
- Review application logs.
- Verify network connectivity.
- Verify the Discord bot token.
- Restart the application if necessary.

### 9.2 Bot Does Not Respond

**Category:** Troubleshooting

**Audience:** Students and Instructors

**Problem:** The bot appears online but does not respond to questions.

**Student resolution:**

1. Verify that the question begins with `!ask`.
2. Verify that the question contains text after the command.
3. Verify that the question was submitted in the designated channel.
4. Wait for any active request or cooldown to finish.
5. Contact the instructor if the problem continues.

**Administrator resolution:**

- Verify Message Content Intent.
- Verify Discord channel permissions.
- Verify authorized channel IDs.
- Review application logs.
- Run the automated test suite if necessary.

### 9.3 Bot Returns Test Mode Responses

**Category:** Troubleshooting

**Audience:** Students and Instructors

**Problem:** The bot returns the following message instead of an AI-generated response:

```text
Your question was received! Running in test mode.
```

**Cause:** The application is operating in testing mode.

**Student resolution:**

Notify the instructor if AI-generated responses are expected.

**Administrator resolution:**

1. Verify that Ollama is running.
2. Verify that the required AI model is installed.
3. Verify authorized channel configuration.
4. Set `TEST_MODE=false` in the private `.env` file.
5. Restart the application.
6. Submit a test question in an authorized channel.

### 9.4 Ollama Connection Errors

**Category:** Troubleshooting

**Audience:** Instructors and System Administrators

**Problem:** The application cannot communicate with the Ollama AI server.

**Possible causes:**

- Ollama is not running.
- The Ollama container is stopped.
- The configured server address is incorrect.
- Network or firewall restrictions prevent communication.

**Resolution:**

1. Verify that the Ollama server is running.
2. Verify the `OLLAMA_HOST` configuration.
3. Verify network connectivity.
4. Review Ollama and application logs.
5. Resolve any identified errors.
6. Submit a test question.

Refer to the deployment guide for additional troubleshooting instructions.

### 9.5 AI Model Not Found

**Category:** Troubleshooting

**Audience:** Instructors and System Administrators

**Problem:** Ollama cannot locate the configured AI model.

**Resolution:**

1. Review the models installed on the Ollama server.
2. Verify that `OLLAMA_MODEL` matches an installed model name and tag.
3. Install the required model if necessary.
4. Restart the application if the configuration was changed.
5. Verify that AI-generated responses are returned.

### 9.6 Slow AI Responses

**Category:** Troubleshooting

**Audience:** Students and Instructors

**Possible causes:**

- Initial AI model loading.
- High server resource utilization.
- Large or complex questions.
- Insufficient available memory.
- Network latency.

**Student resolution:**

- Allow the bot sufficient time to respond.
- Avoid submitting duplicate questions.
- Use clear and focused questions.
- Notify the instructor if response delays continue.

**Administrator resolution:**

- Monitor CPU, GPU, and memory utilization.
- Review Ollama logs.
- Review concurrent request limits.
- Evaluate AI model resource requirements.
- Investigate request timeouts.

### 9.7 Request Cooldown and AI Busy Messages

**Category:** Troubleshooting

**Audience:** Students

Request cooldown and AI busy messages are normal application behavior and do not necessarily indicate an application error.

These features protect server resources and help maintain application stability.

Wait for the indicated cooldown period or allow the current AI request to complete before submitting another question.

### 9.8 Incorrect or Inappropriate AI Responses

**Category:** Troubleshooting

**Audience:** Students and Instructors

AI-generated responses may occasionally contain inaccurate, incomplete, or inappropriate information.

**Student resolution:**

- Verify information using course materials.
- Request clarification when necessary.
- Report inaccurate or inappropriate responses to the instructor.
- Avoid executing unfamiliar commands without understanding their purpose.

**Instructor resolution:**

- Review the reported response.
- Verify the accuracy of the information.
- Evaluate the AI prompt and control configuration.
- Recommend corrective changes when necessary.
- Document significant issues.

### 9.9 Escalating Unresolved Issues

**Category:** Troubleshooting

**Audience:** Students, Instructors, and System Administrators

If an issue cannot be resolved using the knowledgebase:

1. Record the date and approximate time.
2. Describe the problem.
3. Record relevant error messages.
4. Document attempted troubleshooting steps.
5. Submit a support request through the designated support process.

Administrators should document resolved issues and update the knowledgebase when appropriate.

Never include confidential credentials or sensitive personal information in support requests.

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

| Maintenance Task | Recommended Frequency |
|---|---|
| Review student support articles | Monthly |
| Review troubleshooting articles | Monthly |
| Verify documentation links | Monthly |
| Review article access permissions | Monthly |
| Review reported technical issues | Weekly |
| Update application configuration articles | After configuration changes |
| Update installation procedures | After deployment changes |
| Review knowledgebase organization | Each semester |
| Review academic integrity guidance | Each semester |

### 10.3 Article Update Procedures

When an existing article requires modification:

1. Identify the article requiring an update.
2. Review the existing article content.
3. Verify the updated technical information.
4. Update the corresponding documentation in GitHub.
5. Update the article in UVDesk.
6. Review formatting and access permissions.
7. Update the article's last modified date.
8. Publish the revised article.
9. Verify that the updated article displays correctly.

### 10.4 Creating New Support Articles

New articles should be created when:

- New application features are introduced.
- Application configuration requirements change.
- Frequently reported issues are identified.
- Existing troubleshooting procedures are insufficient.
- Deployment procedures change.
- Instructors identify additional student support requirements.

New articles should follow the article standards defined in Section 5.3.

### 10.5 Retiring Outdated Articles

Articles that are no longer applicable should be reviewed before removal.

Where supported, outdated articles should be archived or unpublished rather than permanently deleted.

Verify that related documentation does not contain broken links after an article is removed.

### 10.6 Documentation Version Control

The project's GitHub repository serves as the version-controlled source for knowledgebase documentation.

Significant documentation changes should include:

- A descriptive Git commit message.
- An updated development log entry when appropriate.
- Updated references to related project documentation.
- Verification that the corresponding UVDesk articles reflect the latest approved information.

### 10.7 Knowledgebase Backup and Recovery

Maintain backups of knowledgebase content using the organization's approved backup procedures.

The GitHub repository provides a recoverable copy of the project's Markdown documentation.

UVDesk-specific settings, article metadata, access permissions, and other configuration information may require separate backups.

Backup procedures should be verified by the responsible system administrator.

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

Before publishing the knowledgebase, verify the following:

- [ ] All required knowledgebase categories are documented.
- [ ] Student support articles are complete.
- [ ] Instructor support articles are complete.
- [ ] Troubleshooting articles are complete.
- [ ] Maintenance procedures are documented.
- [ ] Technical information matches the current application.
- [ ] Example commands and configuration settings are accurate.
- [ ] Documentation links are functional.
- [ ] No confidential credentials are included.
- [ ] Outstanding development tasks are identified.

### 11.2 UVDesk Deployment Validation Checklist

After configuring the knowledgebase in UVDesk, verify the following:

- [ ] Administrative access is available.
- [ ] Required knowledgebase categories have been created.
- [ ] Student support articles have been published.
- [ ] Instructor support articles have been configured.
- [ ] Troubleshooting articles have been published.
- [ ] Article formatting displays correctly.
- [ ] Search functionality returns relevant articles.
- [ ] Documentation links are functional.
- [ ] Student access permissions are correct.
- [ ] Administrative information is appropriately restricted.
- [ ] Maintenance responsibilities have been assigned.
- [ ] Backup and recovery procedures have been established.

### 11.3 Current Validation Status

| Validation Area | Status |
|---|---|
| Knowledgebase organization | Documented |
| UVDesk setup procedures | Documented |
| Student support articles | Drafted |
| Instructor support articles | Drafted |
| Troubleshooting articles | Drafted |
| Maintenance procedures | Documented |
| Live Discord functionality | Verified |
| Production AI functionality | Pending validation |
| UVDesk administrative access | Pending confirmation |
| UVDesk category creation | Pending |
| UVDesk article publication | Pending |
| Knowledgebase access permissions | Pending validation |
| Knowledgebase search functionality | Pending validation |

### 11.4 Acceptance Criteria

The knowledgebase will be considered ready for operational use when:

- All required support articles have been reviewed and approved.
- Articles accurately reflect the application's functionality.
- Students can locate and access relevant support information.
- Administrative information is appropriately protected.
- Search functionality and documentation links operate correctly.
- Maintenance responsibilities have been established.
- All applicable validation checklist items have been completed.

### 11.5 Conclusion

The CPT Discord Help Bot knowledgebase provides a structured support resource for students, instructors, and system administrators.

The project's GitHub repository maintains a version-controlled copy of the knowledgebase documentation.

Final UVDesk implementation, publication, and validation require access to the intended UVDesk installation and authorization from the responsible administrator.
