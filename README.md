# Call Bot

Voice calling assistant that drives a browser dialer, plays spoken prompts, listens for replies, and continues the call flow from those answers.

## What it does

- Opens the configured dialer in Chrome
- Logs in with credentials from environment variables
- Plays prompt audio during a live call
- Transcribes the other party's speech
- Continues or transfers based on the conversation

## Setup

```bash
git clone https://github.com/waleedahmedwaheed/call-bot.git
cd call-bot
python -m venv .venv
.venv\Scripts\activate
pip install selenium SpeechRecognition playsound nltk
```

Set these environment variables before running:

```env
VICIDIAL_USERNAME=your_username
VICIDIAL_PASSWORD=your_password
VICIDIAL_URL=https://your-dialer.example/agc/vicidial.php
CHROMEDRIVER_PATH=driver/chromedriver.exe
```

Place the Google speech credentials JSON in `config/` on your machine only. Keep dialer credentials and service-account files out of git.

## Run

```bash
python main.py
```

## License

MIT
