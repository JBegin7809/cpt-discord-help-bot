# Project Proposal

## 1. Project Identification
- Project Title: cpt-discord-help-bot
- Course: CPT 273
- Term: Fall 2026
- Student Name(s): Jeff Begin, Alan Crawford
- Primary Contact: Project 1 – Group 1 Channel
- Proposed Start Date: November 1, 2026
- Proposed End Date: December 6, 2026

---

### Revision History

- **November 16, 2026:** Updated the proposed project architecture to target Ollama for local AI processing, based on instructor feedback.

---

## 2. Project Selection & Motivation
We as a team chose this idea because of the relevance and availability of large language models. We both have interest in working more with them for our careers and believe this project would aid us in gaining experience in both LLMs and integrating them into user environments. Our team has experience with utilizing Python to manipulate data and publish via Discord web-hooks, so we know where to start. We also have experience with setting up LLMs to fulfill a specified purpose for its user, with one of us having taken Introduction to AI Applications as a class.
This project also aligns with our interest in software development and automation. It will give us hands-on experience working with APIs, integrating AI into applications, and developing a tool that other students can use. We believe these skills will be valuable in future coursework and careers in information technology.

---

## 3. Problem Statement
Students sometimes need additional help understanding course material, especially when working on assignments outside of class. They may have questions about programming concepts, syntax, or functions when an instructor or another student is not available to help.
Our project would address this need by providing a Discord chatbot that students can use to ask basic questions and receive explanations. The goal is to help students better understand the material and work through problems on their own rather than having the chatbot complete their assignments. This could also provide a foundation for future projects and improvements.

---

## 4. Proposed Solution Overview
Our proposed project is to develop a Python-based Discord bot that allows students to ask questions about course material through a designated Discord channel. The bot will receive messages, send questions to an LLM through the Ollama API, and return responses to the channel. The LLM will be configured to provide educational guidance, such as explaining programming concepts, syntax, and functions, without providing complete assignment solutions. Our initial goal is to create a fully functional bot that communicates with Ollama. The program will include basic error handling for failed requests and connection issues. The bot will be designed to connect to a locally hosted Ollama server within the CPT network once the school's AI server becomes available. The initial project will not include generating complete assignments or advanced features such as managing multiple conversations across different channels. If time permits, we would like to explore support for additional LLM APIs.

---

## 5. Technical Stack & Tools

- **Operating System(s):** Linux, using the environment provided within the CPT network.
- **Programming Language(s):** Python.
- **Frameworks / Libraries:** discord.py for receiving and responding to Discord messages, requests or the Ollama Python library for communicating with the locally hosted LLM, python-dotenv for managing environment variables, and Python's built-in logging module for troubleshooting.
- **Databases / Storage:** Local log files for errors and program activity. A database is not planned for the initial project.
- **Infrastructure (VMs, containers, etc.):** A Linux virtual machine or container hosted within the cpt.internal network. The bot will connect to the designated Discord server and communicate with Ollama running on the school's local AI server once it becomes available.
- **Tools (Git, CI, monitoring, APIs, etc.):** Git and GitHub for version control, VS Code for development, Discord for testing, Ollama for generating AI responses, and Python logging for monitoring and troubleshooting.

We will organize the Python program into manageable components and provide documentation explaining how to install, configure, troubleshoot, and update the bot. Configuration settings, including the Ollama server address and Discord bot credentials, will be stored separately from the source code to make the project easier to maintain and more secure.


---

## 6. Prerequisite Knowledge & Skills
  I (Alan Crawford) have worked with setting up system prompts with LLMs before to ensure output stays appropriate to the project's purpose. I am taking Intro to AI Applications and have experience through Process Automation and Capstone of creating code to handle sending and receiving data. I will need to sharpen my skills on prompting to ensure our LLM of choice responds within our guidelines. Other than that, I feel comfortable taking on the coding work that will come with building the Python program for this project.

  I (Jeff Begin) have experience using Python, APIs, JSON data, automation, and Discord webhooks through previous coursework in Process Automation. I also have experience working with Linux, virtual machines, logging, error handling, and scheduling tasks using CRON. These skills will help me develop and troubleshoot the Python program for this project. I would like to learn more about LLM APIs, Discord bots, and how to securely integrate them.


---

## 7. Project Scope & Deliverables
**Minimum Viable Product (MVP):**
A fully functioning Python Discord bot that can receive questions from students, send them to an LLM through the Ollama API, and return responses to a designated Discord channel. The bot will provide educational explanations rather than complete assignment solutions and include basic error handling.

**Required Deliverables:**
The completed Python program, LLM system prompt, GitHub repository containing the source code, installation and configuration documentation, testing results, weekly team meeting minutes, and a final presentation demonstrating the working bot.

**Optional Stretch Goals:**
If time permits, we would like to improve conversation handling, explore additional features that could make the bot more useful to students, and expand support for different locally hosted models through Ollama.

---

## 8. Milestones & Timeline
Phase 1 (Nov 8–14): Research Ollama and available locally hosted LLM models, and plan the Discord bot.

Phase 2 (Nov 15–21): Develop the Python Discord bot and connect it to the Ollama API.

Phase 3 (Nov 22–24): Configure and refine the LLM system prompt to provide appropriate educational responses.

Phase 4 (Nov 25–29): Test the bot, troubleshoot issues, and improve error handling.

Phase 5 (Nov 30–Dec 3): Complete documentation, prepare the presentation, and perform final testing.

Phase 6 (Dec 4–6): Review the completed project, demonstrate the working bot, and submit all required materials.

---

## 9. Risks, Constraints & Dependencies
The largest technical risks for this project are the availability of the school's local AI server, connection failures with Ollama, and possible issues with Discord bot permissions. We will need to include error handling and logging to identify and troubleshoot these problems. The performance of the locally hosted LLM may also depend on the available server hardware.

Another challenge is the limited time available to complete the project before December 6, 2026. To manage this, we will focus on developing a working Discord bot that communicates with Ollama before attempting additional features.

The project will also depend on receiving Discord bot credentials, having access to the CPT network, and being able to connect to a locally hosted Ollama server. Since the school's AI server is not currently available, we will plan for alternative testing methods, such as a temporary local Ollama installation or simulated API responses. We will test these connections as early as possible and work with our instructor if access or permission issues arise.

---

## 10. Security, Ethics & Safety Considerations
  The main security concerns for this project involve protecting Discord bot credentials, student information, and connections to the locally hosted Ollama server. We will store Discord bot credentials and configuration settings in environment variables rather than directly in the Python code. The bot will only be given the Discord permissions needed to function.

Since the bot will operate within the CPT network and communicate with a locally hosted Ollama server, we will follow the network access requirements provided by our instructor. We will inform students that their questions are processed by the school's local AI server and remind them not to share personal or sensitive information.

We will use logging to monitor errors and troubleshoot problems while avoiding the unnecessary collection of student information. The bot will also be configured to provide educational explanations rather than complete assignment solutions. Since LLMs can sometimes provide incorrect information, students will be encouraged to verify answers and use the bot as a learning tool rather than a replacement for their instructor.

---

## 11. Team Structure (If Applicable)
  Alan Crawford and Jeff Begin will work together to develop, test, and document the Discord bot. We will divide responsibilities based on our experience and the needs of the project, with both team members contributing to development and troubleshooting.

  We will communicate through Discord and meet at least once a week to discuss progress, assign tasks, and address any problems. We will document our meetings and submit meeting minutes as required by the instructor.

  If disagreements arise, we will discuss possible solutions and work toward an agreement. If necessary, we will ask our instructor for guidance. We will divide the workload as evenly as possible and use GitHub to track our progress and contributions.

---

## 12. Documentation & Knowledge Transfer Plan
  We will document our Python code and the LLM system prompts used by the Discord bot. Our GitHub repository will include a README.md file explaining the project's purpose, requirements, installation, configuration, and basic usage.

We will also provide instructions for deploying and maintaining the bot within the CPT network, including how to configure environment variables, troubleshoot common errors, and configure the connection to the locally hosted Ollama server. We will document these procedures in the UVDesk knowledgebase so future students and administrators can access them.

The program will be organized to make it easier for future students to understand, maintain, and expand. Our documentation will explain how the main components work together and how additional locally hosted models through Ollama or other features could be added in the future.

---

## 13. Faculty/cpt.internal Resources Requested
- VM Access
- Internet Access
- Access to the CPT internal network for development and deployment.
- Discord bot token credentials provided by the instructor.
- A dedicated Discord channel for testing and communicating with the bot.
- Access to the school's local AI server running Ollama once it becomes available.
- Permission to install required Python libraries and run the bot on the assigned VM or container.
- UVDesk knowledgebase access, if additional permissions are required.
- No additional hardware is expected to be required beyond the school's existing AI server and assigned development environment.

---

## 14. Acknowledgement of Expectations
By submitting this proposal, I acknowledge that:
- This is a self-directed technical project
- I am responsible for research and troubleshooting
- Evaluation will consider process, documentation, and professionalism

**Signature (Name & Date):**

Student 1:   Alan Crawford III           Date: 11/6/2026

Student 2:  Jeff Begin                   Date: 11/7/2026

Instructor: ____________________________ Date: _______________

---

## Appendix A - Final Implementation Summary

**Date:** December 5, 2026

### A.1 Purpose

This appendix documents the development progress,
implementation changes, testing results, and
remaining requirements for the CPT Discord Help Bot.

The original project proposal, objectives, timeline,
and acknowledgement of expectations remain unchanged
to preserve the historical project record.

### A.2 Project Objectives

The primary project objective remains the development
of a Python-based Discord bot that provides students
with educational assistance through a locally hosted
large language model using Ollama.

The application is designed to explain programming
concepts, provide educational guidance, and assist
students with troubleshooting without intentionally
providing complete assignment solutions.

The application continues to support the original
educational objectives established in the proposal.

### A.3 Implementation Changes

During development, the project architecture evolved
to address technical requirements, infrastructure
availability, and demonstration requirements.

The original proposal identified the school's local
AI server as the intended Ollama hosting environment.

The current implementation provides a portable
Docker Compose deployment containing separate
Discord bot and Ollama services.

The application can also be configured to communicate
with an external Ollama server when appropriate
access and authorization are available.

A separate Discord server was established for
development, testing, and project demonstration.

Temporary external AI services were used during
development before transitioning to the current
Ollama-based implementation.

### A.4 Current Technical Architecture

| Component | Implementation |
|---|---|
| Programming language | Python |
| Discord integration | discord.py |
| AI platform | Ollama |
| Base AI model | Qwen 3.5 9B |
| Custom AI model | helpbot |
| AI communication | Ollama Python library |
| Configuration management | python-dotenv |
| HTTP error handling | HTTPX |
| Application logging | Python logging |
| Container platform | Docker |
| Container orchestration | Docker Compose |
| Container networking | Docker bridge network |
| Model storage | Persistent Docker volume |
| GPU acceleration | Optional NVIDIA configuration |
| Version control | Git and GitHub |
| Development environment | Visual Studio Code |
| Knowledgebase documentation | Markdown and planned UVDesk publication |

AI inference is performed locally within the
configured Ollama hosting environment.

Discord communication continues to require
internet connectivity.

### A.5 Minimum Viable Product Implementation

| Original MVP Requirement | Implementation Status |
|---|---|
| Python-based Discord bot | Implemented |
| Receive student questions | Implemented |
| Communicate with the Ollama API | Implemented |
| Return AI responses to Discord | Implemented |
| Provide educational guidance | Prompt implemented; final evaluation pending |
| Basic application error handling | Implemented and expanded |

The original minimum viable product functionality
has been implemented at the development level.

Final deployment and live integration validation
remain necessary before the application can be
considered fully validated.

### A.6 Additional Application Functionality

The project implementation includes functionality
beyond the original minimum viable product:

- Built-in greeting responses.
- Built-in help responses.
- Built-in acknowledgement responses.
- Long AI response message splitting.
- Authorized Discord channel restrictions.
- Per-user request cooldowns.
- Concurrent AI request protection.
- Test and production operating modes.
- Rejection of messages from other bots.
- Automatic Discord mention suppression.
- Discord token startup validation.
- AI timeout and connection error handling.
- Empty AI response handling.
- Configurable application settings.
- Automated application testing.
- Docker-based application deployment.
- Persistent AI model storage.
- Optional GPU acceleration.
- Ollama service health checks.
- Expanded application security controls.

### A.7 Security and Educational Considerations

The application incorporates security and
educational safeguards consistent with the
original proposal.

Implemented security measures include:

- Environment-based credential management.
- Separation of confidential configuration
  from application source code.
- Restricted Discord channel access.
- Automatic Discord mention suppression.
- Non-root application container execution.
- Read-only application container filesystem.
- Linux capability restrictions.
- Container privilege escalation restrictions.
- Restricted Docker build context.
- No published Ollama API port in the
  provided Docker Compose configuration.

The custom AI model includes instructions
intended to encourage educational explanations,
appropriate student assistance, and academic
integrity.

These instructions do not guarantee that every
AI-generated response will be accurate or
appropriate.

Students should verify AI-generated information
and avoid submitting personal, confidential,
or sensitive information.

Final container security and educational response
validation remain outstanding.

### A.8 Required Deliverables

| Required Deliverable | Current Status |
|---|---|
| Completed Python program | Implemented |
| LLM system prompt | Implemented; final evaluation pending |
| GitHub repository | Established; final integration pending |
| Installation and configuration documentation | Updated; final review pending |
| Testing results | Automated results recorded; final validation pending |
| Weekly team meeting minutes | Recorded; completeness review pending |
| Final project presentation | Scheduled |

The project repository also includes Docker
configuration files, automated test programs,
an environment configuration template, and
supporting administrative documentation.

### A.9 Automated Testing Results

The following results were recorded during
the final development review on December 5, 2026.

| Validation Item | Result |
|---|---|
| Discord bot automated checks | 68 passed |
| Ollama client unit tests | 12 passed |
| Total automated checks | 80 passed |
| Failed automated checks | 0 |
| Automated check pass rate | 100% |
| Python syntax validation | Passed |
| Python dependency validation | Passed |
| Final regression testing | Pending |
| Final Docker runtime validation | Pending |
| Final live Discord integration validation | Pending |
| Final AI response quality evaluation | Pending |

Automated testing provides evidence of application
behavior under the tested conditions.

These results do not independently establish
complete production deployment readiness.

Additional runtime and integration testing is
required to validate the final configuration.

### A.10 Documentation and Knowledge Transfer

The project includes the following supporting
documentation:

| Document | Purpose |
|---|---|
| [README.md](README.md) | Project overview, configuration, installation, and usage |
| [Deployment Guide](docs/deployment-guide.md) | Installation, deployment, testing, security, maintenance, and troubleshooting |
| [UVDesk Knowledgebase](docs/uvdesk-knowledgebase.md) | Student support, instructor support, troubleshooting, and knowledgebase maintenance |
| [Development Log](docs/development-log.md) | Development history, implementation decisions, and testing results |
| [Meeting Minutes](meeting-minutes/) | Team communication, task assignments, and project progress |
| proposal.md | Original project objectives and implementation history |

The documentation is intended to support future
students, instructors, developers, and system
administrators responsible for maintaining or
expanding the application.

The UVDesk knowledgebase content has been
prepared in the project repository.

Publication within the intended UVDesk installation
remains subject to administrative access,
authorization, and operational validation.

UVDesk is not required for normal application
runtime operation.

### A.11 Team Responsibilities

The project continues to be a collaborative
development effort between Alan Crawford and
Jeff Begin.

Primary areas of responsibility include:

**Alan Crawford**

- AI model research and configuration.
- LLM system prompt development.
- Ollama integration.
- Docker integration.
- AI-related deployment documentation.

**Jeff Begin**

- Discord bot development.
- Discord API integration.
- Application configuration and security.
- Application error handling.
- Automated testing.
- Project documentation.
- Final application and documentation review.

Both team members contribute to troubleshooting,
testing, documentation, and project coordination.

### A.12 Known Limitations

The current application has the following
known limitations:

- AI-generated responses may contain inaccurate
  or incomplete information.
- Educational prompt instructions do not
  guarantee appropriate AI behavior.
- AI requests do not retain conversation history.
- AI response generation is limited to 512 tokens.
- Request cooldown records are stored in memory.
- Active AI request tracking is stored in memory.
- Distributed request coordination is not implemented.
- A dedicated AI request queue is not implemented.
- Application performance depends on the
  available hosting hardware.
- Final application performance requirements
  have not been measured.
- The Ollama container image tag remains unpinned.
- Institutional deployment has not been validated.

Optional stretch goals remain potential
future development opportunities.

### A.13 Outstanding Project Requirements

- [ ] Complete final documentation consistency review.
- [ ] Verify weekly meeting minutes completeness.
- [ ] Complete final automated regression testing.
- [ ] Validate the final Docker Compose configuration.
- [ ] Verify application container startup.
- [ ] Verify container security controls.
- [ ] Recreate and validate the custom AI model.
- [ ] Complete final live Discord integration testing.
- [ ] Evaluate educational AI response quality.
- [ ] Complete clean installation testing.
- [ ] Record final deployment validation results.
- [ ] Coordinate final repository integration.
- [ ] Merge approved changes into the main branch.
- [ ] Push approved changes to GitHub.
- [ ] Complete final presentation preparation.
- [ ] Demonstrate the working application.
- [ ] Submit required project materials.

### A.14 Institutional Deployment Requirements

The following requirements remain dependent on
institutional resources and authorization:

- Confirm availability of the school's AI server.
- Confirm access to the intended hosting environment.
- Confirm institutional network requirements.
- Confirm approved Discord server configuration.
- Obtain institutional deployment authorization.
- Confirm UVDesk administrative access.
- Obtain knowledgebase publication approval.
- Publish and validate approved support articles.

The portable Docker deployment provides an
alternative demonstration environment while
institutional deployment requirements are
being resolved.

### A.15 Project Timeline and Presentation

The original proposal established December 6, 2026,
as the planned project completion target.

The final project presentation is scheduled for:

**Date:** December 10, 2026

**Time:** 10:00 AM

**Format:** In-person presentation and application demonstration.

The original project timeline remains unchanged
within Section 8 of this proposal.

The scheduled presentation date does not
independently establish a revised submission
deadline.

### A.16 Current Project Status

As of December 5, 2026, the CPT Discord Help Bot
has progressed from the original project proposal
to an implemented Python application with
Ollama integration, Docker deployment configuration,
expanded security controls, automated testing,
and comprehensive supporting documentation.

All 80 previously recorded automated application
checks passed.

The application improvements have been committed
to the final-review development branch.

Documentation review, final regression testing,
live deployment validation, repository integration,
and presentation preparation remain outstanding.

The project continues to address the original
educational objectives and minimum viable product
requirements established in this proposal.

This appendix records the current implementation
status without replacing or modifying the original
project commitments.