# Korean Grammar Corrector

A Telegram bot for Korean text. It watches one chat and replies to messages containing grammar or spelling mistakes with a corrected version. Corrections come from Google's Gemini API. If a message is already correct, the bot stays silent.

The prompt asks Gemini to fix only real errors (grammar, spelling, punctuation, tense, sentence structure) and to keep the original wording and style. For Korean, it also tells the model not to alter valid spacing, politeness level or word choice.

## Requirements

- Python 3 (developed with 3.13)
- A Telegram `API_ID` and `API_HASH` from [my.telegram.org](https://my.telegram.org)
- A bot token from [@BotFather](https://t.me/BotFather)
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

## Setup

```bash
git clone https://github.com/AynamMohammadarazi/KoreanGrammarCorrector-Bot-for-Telegram.git
cd KoreanGrammarCorrector-Bot-for-Telegram
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create a file named `.env` in the project root:

```env
API_ID=
API_HASH=
BOT_TOKEN=
TARGET_CHAT_ID=
GEMINI_API_KEY=
```

| Variable | Description |
| --- | --- |
| `API_ID`, `API_HASH` | Telegram API credentials |
| `BOT_TOKEN` | Token of your bot |
| `TARGET_CHAT_ID` | Numeric ID of the chat to watch (supergroup IDs start with `-100`) |
| `GEMINI_API_KEY` | Gemini API key |

To use the bot in a group, add it to the group and turn off its privacy mode in BotFather (`/setprivacy`), or make it an admin. Otherwise it cannot see ordinary messages.

## Run

```bash
python src/main.py
```

Send `/start` to the bot to check that it is online, then post a message in the target chat:

> **You:** 저는 어제 학교에 가요.
>
> **Bot:** 저는 어제 학교에 갔어요.

## Notes

- The model is set in `src/utils.py` (`gemini-3.8-flash`). Google retires older models over time, so check the [model list](https://ai.google.dev/gemini-api/docs/models) if requests start failing.
- Messages in the target chat are sent to the Gemini API and written to the console log.
- Telethon creates a `bot.session` file on first run. Like `.env`, it grants access to your bot, so keep it private. Both are ignored by git.

## Project structure

```
src/main.py    Telegram client and message handlers
src/utils.py   Gemini prompt and API call
```
