# CPT Discord Help Bot
# Local testing for Discord message handling

import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

from bot import (
    client,
    split_message,
    split_markdown_message,
    get_remaining_cooldown,
    record_user_request,
    user_cooldowns,
    get_request_cooldown,
    get_max_concurrent_requests,
    active_requests,
    can_accept_request,
    register_active_request,
    release_active_request, 
    get_allowed_channel_ids,
    is_channel_allowed,
    get_local_response,
)


async def test_ask_command():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.content = "!ask What is a Python function?"
    message.channel.send = AsyncMock()

        # Simulate the bot's identity
    with patch.object(
        type(client), "user", new_callable=lambda: MagicMock()
    ):
        # Process the simulated message
        await client.on_message(message)

            # Verify that the bot responded correctly
    message.channel.send.assert_awaited_once_with(
        "Your question was received! Running in test mode."
    )

    print("PASS: !ask command received the expected test response")

async def test_empty_question():
    # Create a simulated Discord message without a question
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.content = "!ask"
    message.channel.send = AsyncMock()

    # Simulate the bot's identity
    with patch.object(
        type(client), "user", new_callable=lambda: MagicMock()
    ):
        await client.on_message(message)

    # Verify that the bot requests a question
    message.channel.send.assert_awaited_once_with(
        "Please include a question after !ask."
    )

    print("PASS: Empty question handled correctly")

async def test_regular_message():
    # Create a regular Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.content = "Hello everyone!"
    message.channel.send = AsyncMock()

    # Simulate the bot's identity
    with patch.object(
        type(client), "user", new_callable=lambda: MagicMock()
    ):
        await client.on_message(message)

    # Verify that the bot did not respond
    message.channel.send.assert_not_awaited()

    print("PASS: Regular messages are ignored correctly")

async def test_bot_own_message():
    # Create a simulated message
    message = MagicMock()
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()

    # Simulate the bot's identity
    bot_user = MagicMock()
    message.author = bot_user

    with patch.object(type(client), "user", new=bot_user):
        await client.on_message(message)

    # Verify the bot ignored its own message
    message.channel.send.assert_not_awaited()

    print("PASS: Bot ignores its own messages")

async def test_other_bot_message():
    # Create a simulated message from another Discord bot
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = True
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()

    # Simulate the bot's identity and mock AI integration
    with (
        patch.object(type(client), "user", new=MagicMock()),
        patch("bot.TEST_MODE", True),
        patch("bot.get_ollama_response") as mock_ai
    ):
        await client.on_message(message)

    # Verify that no Discord response or AI request occurred
    message.channel.send.assert_not_awaited()
    mock_ai.assert_not_called()

    print("PASS: Messages from other Discord bots are ignored")



async def test_ai_integration():
    # Create a simulated student question
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 123456789
    message.author.bot = False
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789

    # Simulate an AI response without contacting Ollama
    with (
        patch.object(type(client), "user", new=MagicMock()),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch("bot.user_cooldowns", {}),
        patch("bot.active_requests", set()),
        patch(
            "bot.get_ollama_response",
            return_value="Python is a programming language."
        )
    ):
        await client.on_message(message)

    # Verify that Discord received the AI response
    message.channel.send.assert_awaited_once_with(
        "Python is a programming language."
    )

    print("PASS: Discord and AI integration works correctly")

async def test_ai_error():
    # Create a simulated student question
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789

    # Simulate an unexpected AI error
    with (
        patch.object(type(client), "user", new=MagicMock()),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch(
            "bot.get_ollama_response",
            side_effect=RuntimeError("Simulated AI failure")
        )
    ):
        await client.on_message(message)

    # Verify that the student receives an error message
    message.channel.send.assert_awaited_once_with(
        "Sorry, an unexpected error occurred. Please try again later."
    )

    print("PASS: AI errors are handled correctly")

def test_split_message():
    # Create a simulated AI response with 4,500 characters
    long_response = "A" * 4500

    # Split the response into Discord-sized messages
    chunks = split_message(long_response)

    # Verify that three messages were created
    assert len(chunks) == 3

    # Verify the size of each message
    assert len(chunks[0]) == 2000
    assert len(chunks[1]) == 2000
    assert len(chunks[2]) == 500

    # Verify no text was lost
    assert "".join(chunks) == long_response

    print("PASS: Long AI responses are split correctly")

async def test_long_ai_response():
    # Create a simulated student question
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.content = "!ask Explain Python programming"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789

    # Simulate a long AI response
    long_response = "A" * 4500

    with (
        patch.object(type(client), "user", new=MagicMock()),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch("bot.get_ollama_response", return_value=long_response)
    ):
        await client.on_message(message)

    # Verify that Discord receives three separate messages
    assert message.channel.send.await_count == 3

    # Verify each message contains the correct text
    message.channel.send.assert_any_await("A" * 2000)
    message.channel.send.assert_any_await("A" * 500)

    print("PASS: Long AI responses are sent in multiple messages")

async def test_empty_ai_response():
    # Create a simulated student question
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789

    # Simulate an empty AI response
    with (
        patch.object(type(client), "user", new=MagicMock()),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch("bot.get_ollama_response", return_value="")
    ):
        await client.on_message(message)

    # Verify the bot sends a helpful message
    message.channel.send.assert_awaited_once_with(
        "The AI did not return a response. Please try again."
    )

    print("PASS: Empty AI responses are handled correctly")

def test_split_at_line_break():
    # Create a response containing a line break
    response = "Python is useful.\nPython supports automation."

    # Split using a smaller limit for testing
    chunks = split_message(response, max_length=25)

    # Verify the first message ends at the line break
    assert chunks[0] == "Python is useful.\n"

    # Verify all messages are within the limit
    assert all(len(chunk) <= 25 for chunk in chunks)

    # Verify no text was lost
    assert "".join(chunks) == response

    print("PASS: Messages split at natural line breaks")

def test_split_at_word_boundary():
    # Create a response without line breaks
    response = "Python is a useful programming language."

    # Split using a smaller limit for testing
    chunks = split_message(response, max_length=20)

    # Verify that words are not split
    assert chunks[0] == "Python is a useful "
    assert chunks[1] == "programming "
    assert chunks[2] == "language."

    # Verify all messages are within the limit
    assert all(len(chunk) <= 20 for chunk in chunks)

    # Verify no text was lost
    assert "".join(chunks) == response

    print("PASS: Messages split at word boundaries")

def test_split_message_edge_cases():
    # Test an empty response
    assert split_message("") == []

    # Test a short response
    assert split_message("Hello") == ["Hello"]

    # Test a response exactly at the Discord limit
    response = "A" * 2000
    assert split_message(response) == [response]

    # Test a response one character over the limit
    response = "A" * 2001
    assert split_message(response) == ["A" * 2000, "A"]

    # Test an invalid maximum length
    try:
        split_message("Hello", max_length=0)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")

    print("PASS: Message splitting edge cases handled correctly")

# Test Markdown splitting with regular text
def test_markdown_plain_text():
    response = "Python is a useful programming language."

    # Compare Markdown splitting with standard splitting
    chunks = split_markdown_message(response, max_length=20)

    expected = split_message(response, max_length=20)

    # Verify that both functions produce the same result
    assert chunks == expected

    # Verify that no text was lost
    assert "".join(chunks) == response

    print("PASS: Markdown splitting preserves regular text")

# Test Markdown splitting with a short Python code block
def test_markdown_short_code_block():
    response = '```python\nprint("Hello, world!")\n```'

    # Process the Markdown response
    chunks = split_markdown_message(response)

    # Verify that only one message was created
    assert len(chunks) == 1

    # Verify that the original formatting was preserved
    assert chunks[0] == response

    # Verify the Discord character limit
    assert len(chunks[0]) <= 2000

    print("PASS: Short Markdown code blocks are preserved")

# Test Markdown splitting with a long Python code block
def test_markdown_long_code_block():
    # Create a long Python code example
    code = 'print("Hello, world!")\n' * 200
    response = "```python\n" + code + "```"

    # Process the long Markdown response
    chunks = split_markdown_message(response)

    # Verify that multiple messages were created
    assert len(chunks) > 1

    # Verify each message stays within Discord's limit
    assert all(len(chunk) <= 2000 for chunk in chunks)

    # Verify each message has opening and closing fences
    for chunk in chunks:
        assert chunk.startswith("```python\n")
        assert chunk.endswith("```")

    print("PASS: Long Markdown code blocks are split correctly")

# Test Markdown splitting with multiple programming languages
def test_markdown_multiple_languages():
    languages = ["python", "bash", "sql", "javascript"]

    for language in languages:
        # Create a long code block
        code = "Example code line\n" * 200
        response = "```" + language + "\n" + code + "```"

        # Process the Markdown response
        chunks = split_markdown_message(response)

        # Verify that multiple messages were created
        assert len(chunks) > 1

        # Verify formatting and character limits
        for chunk in chunks:
            assert chunk.startswith("```" + language + "\n")
            assert chunk.endswith("```")
            assert len(chunk) <= 2000

    print("PASS: Multiple programming languages are preserved")

# Test Markdown splitting with an unfinished code block
def test_markdown_unclosed_code_block():
    # Create a response without a closing code fence
    response = '```python\nprint("Hello, world!")'

    # Process the unfinished Markdown response
    chunks = split_markdown_message(response)

    # Verify that only one message was created
    assert len(chunks) == 1

    # Verify that the missing code fence was added
    assert chunks[0] == response + "\n```"

    # Verify the Discord character limit
    assert len(chunks[0]) <= 2000

    print("PASS: Unfinished Markdown code blocks are closed")

# Test Markdown splitting with mixed text and code
def test_markdown_mixed_content():
    # Create a response containing explanations and code
    introduction = "Here is a Python example:\n\n"
    code = 'print("Hello, world!")\n' * 200
    conclusion = "\n\nThis code demonstrates the print function."

    response = introduction + "```python\n" + code
    response += "```" + conclusion

    # Process the Markdown response
    chunks = split_markdown_message(response)

    # Verify that multiple messages were created
    assert len(chunks) > 1

    # Verify that the introduction and conclusion remain
    assert chunks[0].startswith(introduction)
    assert chunks[-1].endswith(conclusion)

    # Verify message lengths and balanced code fences
    for chunk in chunks:
        assert len(chunk) <= 2000
        assert chunk.count("```") % 2 == 0
        
    print("PASS: Mixed text and code blocks are handled correctly")

# Test Markdown splitting preserves complete code lines
def test_markdown_code_line_preservation():
    # Create a Python code block with multiple lines
    code_line = 'print("Hello, world!")\n'
    code = code_line * 200
    response = "```python\n" + code + "```"

    # Process the Markdown response
    chunks = split_markdown_message(response)

    # Verify that multiple messages were created
    assert len(chunks) > 1

    # Verify that complete lines of code are preserved
    recovered_code = ""

    for chunk in chunks:
        assert len(chunk) <= 2000
        assert chunk.startswith("```python\n")
        assert chunk.endswith("```")

        # Remove the Markdown code fences
        content = chunk[len("```python\n"):-3]

        # Verify each line remains complete
        for line in content.splitlines():
            assert line == code_line.rstrip("\n")

        recovered_code += content

    # Verify that no code was lost or duplicated
    assert recovered_code == code

    print("PASS: Complete lines of code are preserved")

# Test Markdown integration with Discord message handling
async def test_markdown_integration():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.content = "!ask How does Python print work?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789

    # Create a long Markdown AI response
    code = 'print("Hello, world!")\n' * 200
    response = "```python\n" + code + "```"

    # Simulate the Discord bot and AI response
    with (
        patch.object(
            type(client), "user", new_callable=lambda: MagicMock()
        ),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch("bot.get_ollama_response", return_value=response)
    ):
        await client.on_message(message)
    # Retrieve the messages sent to Discord
    chunks = [
        call.args[0]
        for call in message.channel.send.await_args_list
    ]

    # Verify that multiple messages were sent
    assert len(chunks) > 1

    # Verify Markdown formatting and message lengths
    for chunk in chunks:
        assert len(chunk) <= 2000
        assert chunk.startswith("```python\n")
        assert chunk.endswith("```")

    # Verify that no code was lost or duplicated
    recovered_code = "".join(
        chunk[len("```python\n"):-3]
        for chunk in chunks
    )

    assert recovered_code == code

    print("PASS: Discord Markdown integration works correctly")

# Test Discord typing indicator during AI processing
async def test_typing_indicator():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789

    # Create a simulated typing context manager
    typing_context = MagicMock()
    typing_context.__aenter__ = AsyncMock()
    typing_context.__aexit__ = AsyncMock(return_value=False)

    message.channel.typing.return_value = typing_context

    # Simulate the Discord bot and AI response
    with (
        patch.object(
            type(client), "user", new_callable=lambda: MagicMock()
        ),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch(
            "bot.get_ollama_response",
            return_value="Python is a programming language."
        )
    ):
        await client.on_message(message)

    # Verify that the typing indicator was activated
    message.channel.typing.assert_called_once()

    # Verify that the typing context started and stopped
    typing_context.__aenter__.assert_awaited_once()
    typing_context.__aexit__.assert_awaited_once()

    # Verify that the AI response was sent
    message.channel.send.assert_awaited_once_with(
        "Python is a programming language."
    )

    print("PASS: Discord typing indicator works correctly")

# Test typing indicator cleanup during an AI failure
async def test_typing_indicator_error():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789

    # Create a simulated typing context manager
    typing_context = MagicMock()
    typing_context.__aenter__ = AsyncMock()
    typing_context.__aexit__ = AsyncMock(return_value=False)

    message.channel.typing.return_value = typing_context

    # Simulate an unexpected AI failure
    with (
        patch.object(
            type(client), "user", new_callable=lambda: MagicMock()
        ),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch(
            "bot.get_ollama_response",
            side_effect=RuntimeError("Simulated AI failure")
        )
    ):
        await client.on_message(message)

    # Verify that the typing indicator was activated
    message.channel.typing.assert_called_once()

    # Verify that the typing context started and stopped
    typing_context.__aenter__.assert_awaited_once()
    typing_context.__aexit__.assert_awaited_once()

    # Verify that the student received an error message
    message.channel.send.assert_awaited_once()
    error_message = message.channel.send.await_args.args[0]
    assert "unexpected error" in error_message.lower()

    print("PASS: Typing indicator stops during AI failures")

# Test that a student's first request has no cooldown
def test_cooldown_first_request():
    user_id = 1001

    # Isolate cooldown tracking for this test
    with patch.dict(user_cooldowns, {}, clear=True):

        # Verify that a new student has no cooldown
        remaining = get_remaining_cooldown(user_id)

        assert remaining == 0.0

    print("PASS: First request has no cooldown")

# Test that a recent request activates the cooldown
def test_cooldown_active():
    user_id = 1001

    # Isolate cooldown tracking and configuration
    with patch.dict(user_cooldowns, {}, clear=True), patch(
        "bot.REQUEST_COOLDOWN", 10
    ):
        # Simulate the student's first request
        with patch("bot.time.monotonic", return_value=100.0):
            record_user_request(user_id)

        # Simulate another request three seconds later
        with patch("bot.time.monotonic", return_value=103.0):
            remaining = get_remaining_cooldown(user_id)

        # Verify that seven seconds remain
        assert remaining == 7.0

    print("PASS: Active cooldown is calculated correctly")

# Test that the cooldown expires correctly
def test_cooldown_expired():
    user_id = 1001

    # Isolate cooldown tracking and configuration
    with patch.dict(user_cooldowns, {}, clear=True), patch(
        "bot.REQUEST_COOLDOWN", 10
    ):
        # Simulate the student's first request
        with patch("bot.time.monotonic", return_value=100.0):
            record_user_request(user_id)

        # Verify cooldown expires at exactly ten seconds
        with patch("bot.time.monotonic", return_value=110.0):
            assert get_remaining_cooldown(user_id) == 0.0

        # Verify expired cooldown does not become negative
        with patch("bot.time.monotonic", return_value=115.0):
            assert get_remaining_cooldown(user_id) == 0.0

    print("PASS: Cooldown expires correctly")

# Test that students have independent cooldowns
def test_cooldown_independent_users():
    first_user = 1001
    second_user = 1002

    # Isolate cooldown tracking and configuration
    with patch.dict(user_cooldowns, {}, clear=True), patch(
        "bot.REQUEST_COOLDOWN", 10
    ):
        # Record the first student's request
        with patch("bot.time.monotonic", return_value=100.0):
            record_user_request(first_user)

        # Verify the second student is not affected
        with patch("bot.time.monotonic", return_value=103.0):
            assert get_remaining_cooldown(first_user) == 7.0
            assert get_remaining_cooldown(second_user) == 0.0

            # Record the second student's request
            record_user_request(second_user)

        # Verify both students have independent cooldowns
        with patch("bot.time.monotonic", return_value=105.0):
            assert get_remaining_cooldown(first_user) == 5.0
            assert get_remaining_cooldown(second_user) == 8.0

    print("PASS: Student cooldowns are independent")

# Test that repeated requests are rejected during cooldown
async def test_cooldown_repeated_request():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1001
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()

    # Isolate cooldown tracking and configuration
    with patch.dict(user_cooldowns, {}, clear=True), patch(
        "bot.REQUEST_COOLDOWN", 10
    ), patch(
        "bot.TEST_MODE", True
    ), patch.object(
        type(client), "user", new_callable=lambda: MagicMock()
    ):
        # Process the student's first request
        await client.on_message(message)

        # Verify the first request was accepted
        message.channel.send.assert_awaited_once_with(
            "Your question was received! Running in test mode."
        )

        # Reset the simulated message history
        message.channel.send.reset_mock()

        # Process an immediate second request
        await client.on_message(message)

        # Verify the second request was rejected
        message.channel.send.assert_awaited_once()
        response = message.channel.send.await_args.args[0]

        assert "Please wait" in response
        assert "before asking another question" in response

    print("PASS: Repeated requests are rejected during cooldown")

# Test that rejected requests do not reset the cooldown
async def test_cooldown_rejection_no_reset():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1001
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()

    # Isolate cooldown tracking and configuration
    with patch.dict(user_cooldowns, {}, clear=True), patch(
        "bot.REQUEST_COOLDOWN", 10
    ), patch(
        "bot.TEST_MODE", True
    ), patch.object(
        type(client), "user", new_callable=lambda: MagicMock()
    ):
        # Process the student's first request
        with patch("bot.time.monotonic", return_value=100.0):
            await client.on_message(message)

        # Store the original request timestamp
        original_time = user_cooldowns[1001]

        # Reset the simulated message history
        message.channel.send.reset_mock()

        # Submit another request three seconds later
        with patch("bot.time.monotonic", return_value=103.0):
            await client.on_message(message)

        # Verify that the request was rejected
        message.channel.send.assert_awaited_once_with(
            "Please wait 7.0 seconds "
            "before asking another question."
        )

        # Verify that the original timestamp was preserved
        assert user_cooldowns[1001] == original_time

        # Verify that the cooldown expires as originally scheduled
        with patch("bot.time.monotonic", return_value=110.0):
            assert get_remaining_cooldown(1001) == 0.0

    print("PASS: Rejected requests do not reset cooldown")

# Test that empty questions do not trigger a cooldown
async def test_cooldown_empty_question():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1001
    message.content = "!ask"
    message.channel.send = AsyncMock()

    # Isolate cooldown tracking and configuration
    with patch.dict(user_cooldowns, {}, clear=True), patch(
        "bot.REQUEST_COOLDOWN", 10
    ), patch(
        "bot.TEST_MODE", True
    ), patch.object(
        type(client), "user", new_callable=lambda: MagicMock()
    ):
        # Process the empty question
        await client.on_message(message)

        # Verify that the student received a warning
        message.channel.send.assert_awaited_once_with(
            "Please include a question after !ask."
        )

        # Verify that no cooldown was recorded
        assert 1001 not in user_cooldowns
        assert get_remaining_cooldown(1001) == 0.0

        # Reset the simulated message history
        message.channel.send.reset_mock()

        # Submit a valid question
        message.content = "!ask What is Python?"
        await client.on_message(message)

        # Verify that the valid question was accepted
        message.channel.send.assert_awaited_once_with(
            "Your question was received! Running in test mode."
        )

        # Verify that the valid request triggered a cooldown
        assert 1001 in user_cooldowns

    print("PASS: Empty questions do not trigger cooldown")

# Test that requests are accepted after cooldown expiration
async def test_cooldown_request_after_expiration():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1001
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()

    # Isolate cooldown tracking and configuration
    with patch.dict(user_cooldowns, {}, clear=True), patch(
        "bot.REQUEST_COOLDOWN", 10
    ), patch(
        "bot.TEST_MODE", True
    ), patch.object(
        type(client), "user", new_callable=lambda: MagicMock()
    ):
        # Process the student's first request
        with patch("bot.time.monotonic", return_value=100.0):
            await client.on_message(message)

        # Verify the first request was accepted
        message.channel.send.assert_awaited_once_with(
            "Your question was received! Running in test mode."
        )

        # Reset the simulated message history
        message.channel.send.reset_mock()

        # Submit another request after cooldown expiration
        with patch("bot.time.monotonic", return_value=110.0):
            await client.on_message(message)

            # Verify that a new cooldown was activated
            assert get_remaining_cooldown(1001) == 10.0

        # Verify that the second request was accepted
        message.channel.send.assert_awaited_once_with(
            "Your question was received! Running in test mode."
        )

        # Verify that the request timestamp was updated
        assert user_cooldowns[1001] == 110.0

    print("PASS: Requests are accepted after cooldown expiration")

# Test valid request cooldown configuration values
def test_cooldown_valid_configuration():
    # Define valid configuration values and expected results
    valid_values = {
        "10": 10.0,
        "5.5": 5.5,
        "0": 0.0,
        "30": 30.0,
    }

    # Verify each valid configuration value
    for value, expected in valid_values.items():
        with patch.dict(
            "os.environ", {"REQUEST_COOLDOWN": value}
        ):
            assert get_request_cooldown() == expected

    print("PASS: Valid cooldown configuration values are accepted")

# Test invalid request cooldown configuration values
def test_cooldown_invalid_configuration():
    # Define invalid configuration values
    invalid_values = [
        "-10",
        "-0.5",
        "abc",
        "",
        "inf",
        "-inf",
        "nan",
    ]

    # Verify each invalid configuration value
    for value in invalid_values:
        with patch.dict(
            "os.environ", {"REQUEST_COOLDOWN": value}
        ):
            # Verify the default cooldown is returned
            assert get_request_cooldown() == 10.0

    print("PASS: Invalid cooldown values use the default")

# Test missing request cooldown configuration
def test_cooldown_missing_configuration():
    # Simulate a missing environment variable
    with patch.dict("os.environ", {}, clear=True):

        # Verify the default cooldown is returned
        assert get_request_cooldown() == 10.0

    print("PASS: Missing cooldown configuration uses the default")

# Test that requests are accepted when the AI is idle
def test_request_available():
    user_id = 1001

    # Isolate active request tracking and configuration
    with patch("bot.active_requests", set()), patch(
        "bot.MAX_CONCURRENT_REQUESTS", 1
    ):
        # Check whether the student can submit a request
        accepted, rejection_message = can_accept_request(user_id)

        # Verify that the request is accepted
        assert accepted is True
        assert rejection_message is None

    print("PASS: Requests are accepted when the AI is idle")

# Test that students cannot submit overlapping AI requests
def test_request_overlapping():
    user_id = 1001

    # Isolate active request tracking and configuration
    with patch("bot.active_requests", {user_id}), patch(
        "bot.MAX_CONCURRENT_REQUESTS", 2
    ):
        # Attempt another request from the same student
        accepted, rejection_message = can_accept_request(user_id)

        # Verify that the overlapping request is rejected
        assert accepted is False
        assert rejection_message == (
            "You already have an AI request in progress."
        )

    print("PASS: Overlapping student requests are rejected")

# Test that requests are rejected when the AI is at capacity
def test_request_global_limit():
    first_user = 1001
    second_user = 1002

    # Simulate an AI server with no available request slots
    with patch("bot.active_requests", {first_user}), patch(
        "bot.MAX_CONCURRENT_REQUESTS", 1
    ):
        # Attempt a request from another student
        accepted, rejection_message = can_accept_request(second_user)

        # Verify that the request is rejected
        assert accepted is False
        assert rejection_message == (
            "The AI is currently busy. "
            "Please try again shortly."
        )

    print("PASS: Global concurrent request limit is enforced")

# Test active AI request registration and release
def test_request_registration_release():
    user_id = 1001

    # Isolate active request tracking
    with patch("bot.active_requests", set()) as requests:
        # Register the student's request
        register_active_request(user_id)

        # Verify that the request was registered
        assert user_id in requests
        assert len(requests) == 1

        # Release the student's request
        release_active_request(user_id)

        # Verify that the request was removed
        assert user_id not in requests
        assert len(requests) == 0

    print("PASS: Active requests are registered and released correctly")

# Test that the Discord bot rejects requests when the AI is busy
async def test_request_busy_response():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1002
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789

    # Simulate an AI server at maximum capacity
    with (
        patch("bot.active_requests", {1001}),
        patch("bot.MAX_CONCURRENT_REQUESTS", 1),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch.dict(user_cooldowns, {}, clear=True),
        patch.object(
            type(client), "user", new_callable=lambda: MagicMock()
        ),
        patch("bot.get_ollama_response") as mock_ai
    ):
        # Process the student's request
        await client.on_message(message)

        # Verify that the student received the busy message
        message.channel.send.assert_awaited_once_with(
            "The AI is currently busy. "
            "Please try again shortly."
        )

        # Verify that Ollama was not contacted
        mock_ai.assert_not_called()

        # Verify that the rejected request did not trigger a cooldown
        assert 1002 not in user_cooldowns

    print("PASS: Discord bot rejects requests when the AI is busy")

# Test that Discord rejects overlapping requests from the same student
async def test_request_duplicate_response():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1001
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789

    # Simulate a student with an active AI request
    with (
        patch("bot.active_requests", {1001}),
        patch("bot.MAX_CONCURRENT_REQUESTS", 2),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch.dict(user_cooldowns, {}, clear=True),
        patch.object(
            type(client), "user", new_callable=lambda: MagicMock()
        ),
        patch("bot.get_ollama_response") as mock_ai
    ):
        # Process the student's request
        await client.on_message(message)

        # Verify that the duplicate request was rejected
        message.channel.send.assert_awaited_once_with(
            "You already have an AI request in progress."
        )

        # Verify that Ollama was not contacted
        mock_ai.assert_not_called()

        # Verify that the rejected request did not trigger a cooldown
        assert 1001 not in user_cooldowns

    print("PASS: Discord bot rejects overlapping student requests")

# Test automatic request cleanup after a successful AI response
async def test_request_cleanup_success():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1001
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789
    message.channel.typing.return_value = MagicMock()

    # Isolate active requests and simulate a successful AI response
    with (
        patch("bot.active_requests", set()) as requests,
        patch("bot.MAX_CONCURRENT_REQUESTS", 1),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch.dict(user_cooldowns, {}, clear=True),
        patch.object(
            type(client), "user", new_callable=lambda: MagicMock()
        ),
        patch("bot.get_ollama_response") as mock_ai
    ):

        # Configure the simulated asynchronous typing indicator
        message.channel.typing.return_value.__aenter__ = AsyncMock()
        message.channel.typing.return_value.__aexit__ = AsyncMock(
            return_value=False
        )

        # Simulate AI processing
        def simulated_ai_response(question):
            # Verify that the request slot is occupied
            assert 1001 in requests
            return "Python is a programming language."

        mock_ai.side_effect = simulated_ai_response

        # Process the student's request
        await client.on_message(message)

        # Verify that the AI returned a response
        mock_ai.assert_called_once_with("What is Python?")

        message.channel.send.assert_awaited_once_with(
            "Python is a programming language."
        )

        # Verify that the active request slot was released
        assert 1001 not in requests
        assert len(requests) == 0

    print("PASS: Active requests are released after successful responses")

# Test automatic request cleanup after a failed AI response
async def test_request_cleanup_failure():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1001
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789
    message.channel.typing.return_value = MagicMock()

    # Isolate active requests and simulate an AI failure
    with (
        patch("bot.active_requests", set()) as requests,
        patch("bot.MAX_CONCURRENT_REQUESTS", 1),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch.dict(user_cooldowns, {}, clear=True),
        patch.object(
            type(client), "user", new_callable=lambda: MagicMock()
        ),
        patch("bot.get_ollama_response") as mock_ai
    ):

        # Configure the simulated asynchronous typing indicator
        message.channel.typing.return_value.__aenter__ = AsyncMock()
        message.channel.typing.return_value.__aexit__ = AsyncMock(
            return_value=False
        )

        # Simulate an unexpected AI error
        def simulated_ai_failure(question):
            assert 1001 in requests
            raise RuntimeError("Simulated AI failure")

        mock_ai.side_effect = simulated_ai_failure

        # Process the student's request
        await client.on_message(message)

        # Verify that the AI was contacted
        mock_ai.assert_called_once_with("What is Python?")

        # Verify that the student received an error message
        message.channel.send.assert_awaited_once_with(
            "Sorry, an unexpected error occurred. Please try again later."
        )

        # Verify that the active request slot was released
        assert 1001 not in requests
        assert len(requests) == 0

    print("PASS: Active requests are released after failed responses")

# Test automatic request cleanup after an empty AI response
async def test_request_cleanup_empty():
    # Create a simulated Discord message
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1001
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 123456789
    message.channel.typing.return_value = MagicMock()

    # Isolate active requests and simulate an empty AI response
    with (
        patch("bot.active_requests", set()) as requests,
        patch("bot.MAX_CONCURRENT_REQUESTS", 1),
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch.dict(user_cooldowns, {}, clear=True),
        patch.object(
            type(client), "user", new_callable=lambda: MagicMock()
        ),
        patch("bot.get_ollama_response") as mock_ai
    ):

        # Configure the simulated asynchronous typing indicator
        message.channel.typing.return_value.__aenter__ = AsyncMock()
        message.channel.typing.return_value.__aexit__ = AsyncMock(
            return_value=False
        )

        # Simulate an empty AI response
        def simulated_empty_response(question):
            assert 1001 in requests
            return ""

        mock_ai.side_effect = simulated_empty_response

        # Process the student's request
        await client.on_message(message)

        # Verify that the AI was contacted
        mock_ai.assert_called_once_with("What is Python?")

        # Verify that the student received a response
        message.channel.send.assert_awaited_once()

        # Verify that the active request slot was released
        assert 1001 not in requests
        assert len(requests) == 0

    print("PASS: Active requests are released after empty responses")

# Test valid maximum concurrent request configuration
def test_max_concurrent_requests_valid():
    # Simulate a valid environment configuration
    with patch.dict(
        "os.environ", {"MAX_CONCURRENT_REQUESTS": "3"}
    ):
        # Verify that the configured value is returned
        result = get_max_concurrent_requests()

        assert result == 3
        assert isinstance(result, int)

    print("PASS: Valid maximum concurrent request configuration")

# Test invalid maximum concurrent request configurations
def test_max_concurrent_requests_invalid():
    # Define invalid configuration values
    invalid_values = ["0", "-1", "abc", "1.5", "", "NaN", "inf"]

    # Test each invalid configuration value
    for value in invalid_values:
        with patch.dict(
            "os.environ", {"MAX_CONCURRENT_REQUESTS": value}
        ):
            # Verify that the default limit is returned
            result = get_max_concurrent_requests()

            assert result == 1
            assert isinstance(result, int)

    print("PASS: Invalid maximum concurrent request configurations")

# Test missing maximum concurrent request configuration
def test_max_concurrent_requests_missing():
    # Simulate an environment without the configuration
    with patch.dict("os.environ", {}, clear=True):

        # Verify that the default limit is returned
        result = get_max_concurrent_requests()

        assert result == 1
        assert isinstance(result, int)

    print("PASS: Missing maximum concurrent request configuration")

# Test configuration with a single authorized channel
def test_allowed_channel_ids_single():
    with patch.dict(
        "os.environ",
        {"ALLOWED_CHANNEL_IDS": "123456789"}
    ):
        result = get_allowed_channel_ids()

    # Verify that the channel ID is returned correctly
    assert result == {123456789}
    assert isinstance(result, set)

    print("PASS: Single allowed channel ID is loaded correctly")

# Test configuration with multiple authorized channels
def test_allowed_channel_ids_multiple():
    with patch.dict(
        "os.environ",
        {"ALLOWED_CHANNEL_IDS": "123456789,987654321"}
    ):
        result = get_allowed_channel_ids()

    # Verify that both channel IDs are returned correctly
    assert result == {123456789, 987654321}
    assert len(result) == 2

    print("PASS: Multiple allowed channel IDs are loaded correctly")

# Test configuration with duplicate channel IDs
def test_allowed_channel_ids_duplicates():
    with patch.dict(
        "os.environ",
        {"ALLOWED_CHANNEL_IDS": "123456789,123456789,987654321"}
    ):
        result = get_allowed_channel_ids()

    # Verify that duplicate channel IDs are removed
    assert result == {123456789, 987654321}
    assert len(result) == 2

    print("PASS: Duplicate allowed channel IDs are removed correctly")

# Test configuration with whitespace around channel IDs
def test_allowed_channel_ids_whitespace():
    with patch.dict(
        "os.environ",
        {"ALLOWED_CHANNEL_IDS": " 123456789 , 987654321 "}
    ):
        result = get_allowed_channel_ids()

    # Verify that whitespace is removed correctly
    assert result == {123456789, 987654321}
    assert len(result) == 2

    print("PASS: Whitespace in allowed channel IDs is handled correctly")

# Test configuration with invalid channel IDs
def test_allowed_channel_ids_invalid():
    with patch.dict(
        "os.environ",
        {"ALLOWED_CHANNEL_IDS": "abc,-123,0,1.5,123456789"}
    ):
        result = get_allowed_channel_ids()

    # Verify that invalid channel IDs are ignored
    assert result == {123456789}
    assert len(result) == 1

    print("PASS: Invalid allowed channel IDs are handled correctly")

# Test missing allowed channel configuration
def test_allowed_channel_ids_missing():
    with patch.dict("os.environ", {}, clear=True):
        result = get_allowed_channel_ids()

    # Verify that missing configuration returns an empty set
    assert result == set()
    assert isinstance(result, set)

    print("PASS: Missing allowed channel configuration is handled correctly")

# Test access from an authorized Discord channel
def test_authorized_channel_access():
    with (
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789, 987654321})
    ):
        # Verify that both authorized channels are accepted
        assert is_channel_allowed(123456789) is True
        assert is_channel_allowed(987654321) is True

    print("PASS: Authorized Discord channels are accepted correctly")

# Test access from an unauthorized Discord channel
def test_unauthorized_channel_access():
    with (
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789, 987654321})
    ):
        # Verify that unauthorized channels are rejected
        assert is_channel_allowed(555555555) is False

    print("PASS: Unauthorized Discord channels are rejected correctly")

# Test access when no authorized channels are configured
def test_empty_channel_configuration():
    with (
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", set())
    ):
        # Verify that all channels are rejected
        assert is_channel_allowed(123456789) is False
        assert is_channel_allowed(987654321) is False

    print("PASS: Empty channel configuration rejects all channels")

# Test channel authorization during test mode
def test_channel_test_mode_bypass():
    with (
        patch("bot.TEST_MODE", True),
        patch("bot.ALLOWED_CHANNEL_IDS", set())
    ):
        # Verify that test mode bypasses channel restrictions
        assert is_channel_allowed(123456789) is True
        assert is_channel_allowed(555555555) is True

    print("PASS: Test mode bypasses channel restrictions correctly")

# Test that unauthorized requests never reach the AI
async def test_unauthorized_request_integration():
    # Create a simulated student question
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1001
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 555555555

    # Simulate an unauthorized Discord channel
    with (
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch.dict(user_cooldowns, {}, clear=True),
        patch.object(
            type(client), "user", new_callable=lambda: MagicMock()
        ),
        patch("bot.get_ollama_response") as mock_ai
    ):
        # Process the unauthorized request
        await client.on_message(message)

        # Verify that the request is silently ignored
        mock_ai.assert_not_called()
        message.channel.send.assert_not_awaited()

    print("PASS: Unauthorized requests never reach the AI")

# Test that unauthorized requests do not trigger cooldowns
async def test_unauthorized_request_cooldown():
    # Create a simulated student question
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 1001
    message.content = "!ask What is Python?"
    message.channel.send = AsyncMock()
    message.channel.id = 555555555

    # Simulate an unauthorized Discord channel
    with (
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch.dict(user_cooldowns, {}, clear=True),
        patch.object(
            type(client), "user", new_callable=lambda: MagicMock()
        ),
        patch("bot.get_ollama_response") as mock_ai
    ):
        # Process the unauthorized request
        await client.on_message(message)

        # Verify that no cooldown was recorded
        assert 1001 not in user_cooldowns
        mock_ai.assert_not_called()
        message.channel.send.assert_not_awaited()

    print("PASS: Unauthorized requests do not trigger cooldowns")

# Test standard greeting responses
def test_local_response_greetings():
    expected = (
        "Hello! I'm the CPT Discord Help Bot. "
        "How can I help you with your coursework today?"
    )

    for greeting in ["hi", "hello", "hey", "homie"]:
        assert get_local_response(greeting) == expected

    print("PASS: Local response greetings")

# Test case-insensitive greeting responses
def test_local_response_case_insensitive():
    expected = (
        "Hello! I'm the CPT Discord Help Bot. "
        "How can I help you with your coursework today?"
    )

    for greeting in ["HI", "Hello", "HEY", "hElLo"]:
        assert get_local_response(greeting) == expected

    print("PASS: Local response case-insensitive matching")

# Test greeting responses with trailing punctuation
def test_local_response_punctuation():
    expected = (
        "Hello! I'm the CPT Discord Help Bot. "
        "How can I help you with your coursework today?"
    )

    for greeting in ["hi!", "hello?", "hey.", "hello!!!", "hi?!"]:
        assert get_local_response(greeting) == expected

    print("PASS: Local response punctuation handling")

# Test greeting responses with extra whitespace
def test_local_response_whitespace():
    expected = (
        "Hello! I'm the CPT Discord Help Bot. "
        "How can I help you with your coursework today?"
    )

    for greeting in [" hi", "hello ", "  hey  ", "\thi\n", " hi! "]:
        assert get_local_response(greeting) == expected

    print("PASS: Local response whitespace handling")

# Test thank-you responses
def test_local_response_thanks():
    expected = "You're welcome! Happy to help."

    for message in ["thanks", "thank you", "thx", "THANKS!", " Thank you. "]:
        assert get_local_response(message) == expected

    print("PASS: Local response thank-you messages")

# Test local help instructions
def test_local_response_help():
    for message in ["help", "HELP", "help!", " Help? "]:
        response = get_local_response(message)

        assert response is not None
        assert "CPT Discord Help Bot - Help" in response
        assert "!ask" in response
        assert "What is Python?" in response
        assert "How do Linux file permissions work?" in response
        assert "educational guidance" in response

    print("PASS: Local response help instructions")

# Test normal questions that require AI processing
def test_local_response_normal_questions():
    questions = [
        "What is Python?",
        "How do Linux file permissions work?",
        "Hi, what is Python?",
        "Can you help me with Bash?",
        "Thanks for explaining Python.",
        "How do I use Git?"
    ]

    for question in questions:
        assert get_local_response(question) is None

    print("PASS: Local response normal question handling")

# Test empty and punctuation-only messages
def test_local_response_empty_input():
    messages = ["", " ", "   ", "\t", "\n", "!", "???", "..."]

    for message in messages:
        assert get_local_response(message) is None

    print("PASS: Local response empty input handling")

# Test local response integration without connecting to Discord
async def test_local_response_integration():
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 123456789
    message.author.bot = False
    message.channel.id = 123456789
    message.channel.send = AsyncMock()
    message.content = "!ask hi"

    expected = (
        "Hello! I'm the CPT Discord Help Bot. "
        "How can I help you with your coursework today?"
    )

    with patch("bot.TEST_MODE", False), \
         patch("bot.ALLOWED_CHANNEL_IDS", {123456789}), \
         patch("bot.user_cooldowns", {}), \
         patch("bot.active_requests", set()), \
         patch("bot.get_ollama_response") as mock_ai:

        await client.on_message(message)

        message.channel.send.assert_awaited_once_with(expected)
        mock_ai.assert_not_called()

    print("PASS: Local response Discord integration")

# Test local responses while AI request capacity is full
async def test_local_response_ai_busy():
    message = MagicMock()
    message.author = MagicMock()
    message.author.bot = False
    message.author.id = 123456789
    message.author.bot = False
    message.channel.id = 123456789
    message.channel.send = AsyncMock()
    message.content = "!ask hi"

    expected = (
        "Hello! I'm the CPT Discord Help Bot. "
        "How can I help you with your coursework today?"
    )

    with (
        patch("bot.TEST_MODE", False),
        patch("bot.ALLOWED_CHANNEL_IDS", {123456789}),
        patch("bot.user_cooldowns", {}),
        patch("bot.MAX_CONCURRENT_REQUESTS", 1),
        patch("bot.active_requests", {987654321}) as requests,
        patch("bot.get_ollama_response") as mock_ai
    ):
        await client.on_message(message)

        message.channel.send.assert_awaited_once_with(expected)
        mock_ai.assert_not_called()
        assert requests == {987654321}

    print("PASS: Local responses work when AI is busy")

# Run all automated tests
if __name__ == "__main__":
    # Establish a consistent default configuration for automated tests
    with patch("bot.TEST_MODE", True):
        asyncio.run(test_ask_command())
        asyncio.run(test_empty_question())
        asyncio.run(test_regular_message())
        asyncio.run(test_bot_own_message())
        asyncio.run(test_other_bot_message())
        asyncio.run(test_ai_integration())
        asyncio.run(test_ai_error())
        test_split_message()
        asyncio.run(test_long_ai_response())
        asyncio.run(test_empty_ai_response())
        test_split_at_line_break()
        test_split_at_word_boundary()
        test_split_message_edge_cases()
        test_markdown_plain_text()
        test_markdown_short_code_block()
        test_markdown_long_code_block()
        test_markdown_multiple_languages()
        test_markdown_unclosed_code_block()
        test_markdown_mixed_content()
        test_markdown_code_line_preservation()
        asyncio.run(test_markdown_integration())
        asyncio.run(test_typing_indicator())
        asyncio.run(test_typing_indicator_error())
        test_cooldown_first_request()
        test_cooldown_active()
        test_cooldown_expired()
        test_cooldown_independent_users()
        asyncio.run(test_cooldown_repeated_request())
        asyncio.run(test_cooldown_rejection_no_reset())
        asyncio.run(test_cooldown_empty_question())
        asyncio.run(test_cooldown_request_after_expiration())
        test_cooldown_valid_configuration()
        test_cooldown_invalid_configuration()
        test_cooldown_missing_configuration()
        test_request_available()
        test_request_overlapping()
        test_request_global_limit()
        test_request_registration_release()
        asyncio.run(test_request_busy_response())
        asyncio.run(test_request_duplicate_response())
        asyncio.run(test_request_cleanup_success())
        asyncio.run(test_request_cleanup_failure())
        asyncio.run(test_request_cleanup_empty())
        test_max_concurrent_requests_valid()
        test_max_concurrent_requests_invalid()
        test_max_concurrent_requests_missing()
        test_allowed_channel_ids_single()
        test_allowed_channel_ids_multiple()
        test_allowed_channel_ids_duplicates()
        test_allowed_channel_ids_whitespace()
        test_allowed_channel_ids_invalid()
        test_allowed_channel_ids_missing()
        test_authorized_channel_access()
        test_unauthorized_channel_access()
        test_empty_channel_configuration()
        test_channel_test_mode_bypass()
        asyncio.run(test_unauthorized_request_integration())
        asyncio.run(test_unauthorized_request_cooldown())
        test_local_response_greetings()
        test_local_response_case_insensitive()
        test_local_response_punctuation()
        test_local_response_whitespace()
        test_local_response_thanks()
        test_local_response_help()
        test_local_response_normal_questions()
        test_local_response_empty_input()
        asyncio.run(test_local_response_integration())
        asyncio.run(test_local_response_ai_busy())