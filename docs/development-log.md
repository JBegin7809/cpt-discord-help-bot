# CPT Discord Help Bot – Development Log

## November 17, 2026

### Work Completed

- Set up the project in Visual Studio Code on Windows.
- Installed Git and Python.
- Created and activated a Python virtual environment.
- Installed the required Python libraries: `discord.py`, `ollama`, and `python-dotenv`.
- Created `requirements.txt` to track dependencies.
- Created `.gitignore` to exclude virtual environments, credentials, cache files, and logs.
- Created `.env` for Discord and Ollama configuration.
- Created `bot.py` with logging, Discord client configuration, and the `on_ready()` event.
- Created `ollama_client.py` with Ollama configuration and a function to send questions and receive responses.
- Added basic error handling for Ollama API and connection failures.

### Problems Encountered

**PowerShell Execution Policy**

PowerShell initially prevented activation of the Python virtual environment because script execution was disabled.

**Solution:** Used a process-scoped execution policy bypass to activate the virtual environment.

**Ollama Connection**

The school's local AI server is not yet available, so the Ollama connection cannot be tested against the intended server.

**Solution:** Created configurable Ollama connection settings so the server address can be updated later.

### Testing Status

- Python libraries installed successfully.
- Discord connection has not been tested.
- Ollama API requests have not been tested.
- Error handling has been written but still needs testing.
- One VS Code warning remains to be investigated.

### Next Steps

1. Resolve the remaining VS Code warning.
2. Test the Ollama response function.
3. Test connection error handling.
4. Connect the Discord message handler to Ollama.
5. Add Alan's AI system prompts and educational restrictions.
6. Test the complete bot when Discord credentials and the Ollama server become available.

### Outstanding Dependencies

- Discord bot token from the instructor.
- Access to the school's locally hosted Ollama server.
- Confirmation of the AI model that will be used.

## November 23, 2026 – Discord Bot Development and Testing

### Work Completed
- Added Discord message handling using the `!ask` command.
- Added validation for empty questions.
- Implemented a configurable test mode.
- Connected the Discord bot to the Ollama response function.
- Added asynchronous processing and error handling.
- Added Discord token validation.
- Created `test_bot.py` for automated testing.

### Testing Results
Successfully completed six automated tests covering Discord commands, message handling, simulated AI integration, and error handling.

### Current Limitations
- Live Discord testing requires the bot token.
- Real Ollama API testing requires access to an AI server or Ollama Cloud.

### Next Steps
- Continue improving automated tests.
- Test live Discord communication when the token is available.
- Test the Ollama API when access is available.
- Prepare the bot for deployment on the school's Linux server.

## November 23, 2026 – Long AI Response Handling

### Work Completed
- Created `split_message()` to divide AI responses into messages of 2,000 characters or fewer.
- Updated Discord message handling to send long AI responses in multiple messages.
- Added error handling for empty AI responses.
- Expanded automated testing from six to nine tests.

### Testing Results
- All nine automated tests passed.
- Verified that a 4,500-character response splits into three messages (2,000, 2,000, and 500 characters).
- Verified that Discord sends all three messages in simulated testing.
- Confirmed that empty AI responses produce a helpful message.

### Next Steps
- Improve message splitting to avoid breaking words or sentences.
- Test with the live Discord bot and Ollama API when access is available.
- Continue preparing for deployment to the school's Linux server.

## November 23, 2026 – Improved AI Message Splitting

### Work Completed
- Improved the `split_message()` function to prioritize natural line breaks and word boundaries.
- Retained character-based splitting when no natural break is available.
- Preserved the original response text without losing characters.
- Added validation for invalid maximum message lengths.
- Maintained Discord's 2,000-character message limit.

### Testing Results
- Expanded automated testing from nine to twelve tests.
- Verified splitting at natural line breaks.
- Verified splitting at word boundaries.
- Verified handling of empty messages, short messages, character limits, and invalid maximum lengths.
- All twelve automated tests passed successfully.

### Next Steps
- Improve the handling of Markdown formatting and code blocks in long AI responses.
- Test the bot with live Discord and Ollama connections when access becomes available.
- Continue preparing the application for deployment to the school's Linux server.

### Markdown-Aware AI Response Handling

**Development Completed:**
- Implemented the `split_markdown_message()` function.
- Added automatic closing and reopening of Markdown code blocks across multiple Discord messages.
- Preserved programming language identifiers for syntax highlighting.
- Added support for unfinished Markdown code blocks.
- Improved handling of responses containing both explanations and code examples.
- Preserved complete lines of code whenever possible.
- Maintained Discord's 2,000-character message limit.
- Integrated Markdown-aware message splitting into the Discord `on_message()` function.

**Testing Completed:**
- Verified regular text handling.
- Tested short and long Markdown code blocks.
- Tested Python, Bash, SQL, and JavaScript language identifiers.
- Verified unfinished code block handling.
- Tested mixed text and code responses.
- Verified complete code line preservation without losing or duplicating code in the tested examples.
- Successfully tested Markdown integration using simulated Discord messages.
- Completed regression testing with all 20 automated tests passing.

**Current Status:**
- Markdown-aware response handling is implemented and locally tested.
- No errors or warnings reported by VS Code.
- Live Discord and AI API integration testing remains pending.

**Next Steps:**
- Coordinate AI API integration with Alan.
- Contact the instructor regarding Discord access and webhook requirements.
- Perform live end-to-end testing using Groq.
- Transition to the school's local Ollama server when available.

## November 24, 2026

### Discord Typing Indicator

**Development Completed:**
- Implemented a Discord typing indicator within the `on_message()` function.
- Used an asynchronous context manager to display the typing indicator while the AI processes student questions.
- Maintained non-blocking AI request processing using `asyncio.to_thread()`.
- Ensured the typing indicator stops when AI processing completes or encounters an unexpected error.
- Maintained compatibility with existing message handling and error-handling functionality.

**Testing Completed:**
- Added `test_typing_indicator()` to verify successful typing indicator activation and cleanup.
- Added `test_typing_indicator_error()` to verify cleanup during simulated AI failures.
- Completed regression testing of existing bot functionality.
- Verified that all 22 automated tests passed.
- Confirmed successful program execution with an exit code of 0.

**Current Status:**
- Discord typing indicator implemented and locally tested.
- Existing bot functionality remains operational in automated testing.
- Live Discord testing remains pending until the instructor provides the Discord bot token.

**Next Steps:**
- Implement a request cooldown to prevent excessive AI requests.
- Add concurrent request management to protect AI server resources.
- Coordinate AI API integration with Alan.
- Perform live Discord and AI integration testing.

### Request Cooldown and Configuration Validation

**Date:** November 24, 2026

#### Development Completed

- Implemented per-student request cooldowns to prevent excessive requests to the AI service.
- Added a configurable `REQUEST_COOLDOWN` environment variable.
- Established a default cooldown of 10 seconds.
- Used `time.monotonic()` for reliable elapsed-time calculations.
- Implemented independent cooldown tracking for each student.
- Added feedback informing students of their remaining cooldown time.
- Prevented rejected requests from resetting or extending existing cooldowns.
- Ensured empty questions do not activate cooldowns.
- Added configuration validation for negative, non-numeric, empty, and non-finite values.
- Implemented warning messages and automatic fallback to the default cooldown.
- Allowed administrators to disable cooldowns by setting `REQUEST_COOLDOWN=0`.

#### Automated Testing

Added 11 automated tests covering:

- First request handling.
- Active cooldown calculations.
- Cooldown expiration.
- Independent student cooldowns.
- Repeated request rejection.
- Preservation of cooldown timestamps after rejected requests.
- Empty question handling.
- Request acceptance after cooldown expiration.
- Valid configuration values.
- Invalid configuration values.
- Missing configuration values.

#### Testing Results

- Total automated tests: 33
- Successful tests: 33
- Failed tests: 0
- Pass rate: 100%
- Program exit code: 0

All existing regression tests continue to pass.

#### Outstanding Items

- Perform live Discord testing once the bot token is available.
- Verify cooldown behavior with multiple students on a live Discord server.
- Verify integration with the school's local Ollama server.
- Monitor cooldown behavior under actual usage conditions.

## November 24, 2026 - Concurrent Request Protection

### Changes Implemented

- Added configurable maximum concurrent AI requests.
- Added active request tracking using a Python set.
- Added protection against overlapping student requests.
- Added global AI request capacity limits.
- Added friendly rejection messages when the AI is busy.
- Integrated concurrent request protection with the
  existing per-user cooldown system.
- Added automatic request cleanup using a finally block.
- Added validation for maximum concurrent request settings.
- Improved request cleanup protection by moving request
  registration inside the try block.

### Testing

- Verified request availability.
- Verified overlapping request rejection.
- Verified global request limit enforcement.
- Verified request registration and release.
- Verified Discord rejection messages.
- Verified cleanup after successful, failed, and empty
  AI responses.
- Verified valid, invalid, and missing configuration values.
- Completed final regression testing.

### Test Results

- Total automated tests: 45
- Passed: 45
- Failed: 0
- Exit code: 0

### Documentation Updates

- Updated .env.example with MAX_CONCURRENT_REQUESTS.
- Updated README.md with implemented project features.
- Added request cooldown configuration documentation.
- Added concurrent request protection documentation.

### Outstanding Items

- Live Discord integration testing.
- Live Ollama integration testing.
- Evaluate concurrent request limits on the school's AI server.
- Review background-thread cancellation handling.

## December 1, 2026 - Discord Channel Restrictions

### Changes Implemented

- Added the `ALLOWED_CHANNEL_IDS` environment variable to `.env` and `.env.example`.
- Created the `get_allowed_channel_ids()` function to load and validate authorized Discord channel IDs.
- Created the `is_channel_allowed()` function to verify channel authorization.
- Integrated channel authorization into the Discord message handler.
- Added support for multiple authorized channels.
- Added configuration validation and warning messages.
- Implemented silent rejection of unauthorized requests.
- Prevented unauthorized requests from reaching Ollama or triggering user cooldowns.
- Configured production mode to reject requests when no valid channel IDs are provided.
- Maintained unrestricted channel access during test mode.

### Testing

Added 12 automated tests covering:

- Single channel ID validation.
- Multiple channel IDs validation.
- Duplicate channel IDs.
- Whitespace handling.
- Invalid channel IDs.
- Missing channel configuration.
- Authorized channel access.
- Unauthorized channel rejection.
- Empty channel configuration.
- Test mode bypass.
- Unauthorized request integration.
- Unauthorized request cooldown protection.

### Test Results

- Previous automated tests: 45
- New automated tests: 12
- Total automated tests: 57
- Passing tests: 57
- Failed tests: 0
- Exit code: 0

### Documentation

- Updated `README.md` with channel restriction features and configuration instructions.
- Updated `.env.example` with the new configuration variable.

### Outstanding Items

- Obtain the Discord bot token from the instructor.
- Obtain the authorized Discord channel ID.
- Verify channel restrictions in the live Discord environment.
- Test integration with the school's local Ollama server.

### Status

Channel restriction implementation and automated testing completed. Live integration testing remains pending.

## December 1, 2026 - Discord Integration and Deployment Documentation

### Completed Tasks

- Created a private Discord server for application testing and demonstration.
- Registered the CPT Help Bot through the Discord Developer Portal.
- Configured the required gateway intents and bot permissions.
- Installed the bot on the testing server.
- Created a designated Discord channel for testing.
- Configured the Discord bot token and channel ID using the private `.env` file.
- Successfully connected the Python application to Discord.
- Verified live Discord message handling.
- Verified test mode responses.
- Verified per-user request cooldown functionality.
- Created the deployment guide.
- Added the deployment guide link to the README.

### Testing Results

| Test | Result |
|---|---|
| Discord authentication | Passed |
| Discord gateway connection | Passed |
| Bot online status | Passed |
| Student question processing | Passed |
| Test mode response | Passed |
| Request cooldown | Passed |

### Documentation Updates

Created `docs/deployment-guide.md` containing:

- Required technologies and system requirements.
- Discord server and application configuration.
- Bot permissions and token security.
- Authorized channel configuration.
- Windows and Linux installation procedures.
- Python virtual environment setup.
- Environment variable configuration.
- Application startup procedures.
- Automated and manual testing procedures.
- Proposed systemd deployment configuration.
- Security and maintenance recommendations.
- Troubleshooting procedures.

### Outstanding Tasks

- Integrate Alan's Docker Compose configuration.
- Finalize Ollama model selection.
- Complete Docker and Ollama deployment documentation.
- Perform live AI integration testing.
- Verify production channel restrictions.
- Verify live concurrent request protection.
- Validate persistent Linux deployment.
- Complete UVDesk knowledgebase documentation.

### Current Status

The Discord interface is operational and has been successfully tested using a private demonstration server. Full AI integration remains pending the Ollama container configuration and model selection.

## December 1, 2026 - UVDesk Knowledgebase Documentation

### Completed Tasks

- Created `docs/uvdesk-knowledgebase.md`.
- Defined the knowledgebase purpose, intended audience, and scope.
- Established six proposed knowledgebase categories.
- Documented UVDesk setup and configuration procedures.
- Created eight student support articles.
- Created eight instructor support articles.
- Created nine troubleshooting articles.
- Established knowledgebase maintenance procedures.
- Documented maintenance responsibilities and recommended review schedules.
- Created documentation and deployment validation checklists.
- Added the UVDesk knowledgebase link to the project README.

### Documentation Updates

The UVDesk knowledgebase documentation includes:

- Student application usage instructions.
- Instructor configuration and management guidance.
- Academic integrity and appropriate AI usage guidelines.
- Application troubleshooting procedures.
- Security and access control recommendations.
- Documentation version control procedures.
- Knowledgebase backup and recovery recommendations.
- Proposed acceptance criteria.

### Design Decisions

- Maintain knowledgebase documentation in GitHub for version control.
- Separate student-facing content from administrative documentation.
- Use UVDesk as a support resource rather than an application runtime dependency.
- Maintain consistency between the knowledgebase, README, and deployment guide.

### Outstanding Tasks

- Confirm access to the intended UVDesk installation.
- Verify administrative permissions.
- Review and approve knowledgebase articles.
- Create knowledgebase categories in UVDesk.
- Publish approved support articles.
- Validate article visibility and access permissions.
- Verify search functionality and documentation links.
- Update technical articles following production AI integration testing.

### Current Status

The planned UVDesk knowledgebase documentation has been drafted and linked in the project README.

Actual UVDesk implementation and validation remain pending access to the intended installation.

No application source code changes were made during this documentation phase.

## December 4, 2026 - Local Response Handling

### Changes Implemented

- Added the `get_local_response()` function.
- Added built-in responses for greetings and thank-you messages.
- Added usage instructions through the `!ask help` command.
- Implemented case-insensitive matching.
- Added trailing punctuation and whitespace handling.
- Integrated local responses into the Discord message handler.
- Moved local response processing before the AI availability check.
- Preserved student request cooldowns and channel restrictions.
- Prevented unnecessary requests to the Ollama server.

### Issues Identified and Resolved

- Identified a missing return statement in the channel
  authorization function during regression testing.
- Restored production-mode channel authorization.
- Removed an unreachable return statement from the local
  response function.
- Improved isolation of the existing AI integration test.

### Automated Testing

Added 10 automated tests covering:

- Standard greetings.
- Case-insensitive matching.
- Punctuation handling.
- Whitespace handling.
- Thank-you responses.
- Help instructions.
- Normal question handling.
- Empty input handling.
- Mocked Discord integration.
- Local responses when AI request capacity is full.

### Test Results

- Total automated tests: 67
- Passed: 67
- Failed: 0
- Pass rate: 100%

### Documentation Updates

- Updated README.md with local response features.
- Updated deployment-guide.md with local response testing.
- Added a student support article to uvdesk-knowledgebase.md.

### Outstanding Items

- Complete live Discord testing of local responses.
- Coordinate changes with Alan before merging.
- Complete Docker and Ollama integration.
- Perform final end-to-end testing.