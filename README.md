# Telegram Phone Number Checker

A Python script to check if phone numbers are registered on Telegram and retrieve their public profile information.

## Features

- Check if phone numbers have Telegram accounts
- Get public profile information (username, user ID, name)
- Batch processing from file or command line input
- Rate limiting to avoid API bans
- Flood wait handling with automatic retry
- Progress tracking and detailed results

## Requirements

- Python 3.7+
- Telegram API credentials

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Setup

1. **Get Telegram API credentials:**
   - Go to https://my.telegram.org/
   - Sign in with your phone number
   - Create a new application
   - Copy the `API ID` and `API Hash`

2. **Create environment file:**
   ```bash
   cp .env.example .env
   ```
   
3. **Edit `.env` file** with your credentials:
   ```env
   API_ID=your_api_id_here
   API_HASH=your_api_hash_here
   PHONE_NUMBER=your_phone_number_here
   ```

## Usage

### Option 1: Interactive input
```bash
python telegram-phone-validation.py
```
Then enter phone numbers when prompted (space separated).

### Option 2: File input
```bash
python telegram-phone-validation.py -f phones.txt
```

Create `phones.txt` with one phone number per line:
```
+1234567890
+9876543210
+1122334455
```

### Option 3: Custom delay
```bash
python telegram-phone-validation.py -f phones.txt -d 5
```
Use 5-second delay between requests (default: 3 seconds).

## Phone Number Format

Use international format with country code:
- ✅ `+1234567890`
- ✅ `+441234567890`
- ✅ `+919876543210`

## Output Examples

```
[+] Checking 3 phone numbers...
[+] [1/3] Checking +1234567890
[+] [2/3] Checking +9876543210
[+] [3/3] Checking +1122334455

==================================================
Results: 2 successful, 1 failed
==================================================
✓ +1234567890 -> EXISTS (ID: 123456789, Username: @username1)
✓ +9876543210 -> EXISTS (ID: 987654321, Username: N/A)
✗ +1122334455 -> NOT FOUND
```

## Rate Limiting

- Default delay: 3 seconds between requests
- Automatic flood wait handling (max 5 minutes)
- Script stops on flood wait to avoid bans
- Use `-d` flag to adjust delay

## Error Handling

- Invalid phone numbers are skipped
- File reading errors are reported
- Telegram API errors are handled gracefully
- Progress tracking shows successful/failed checks

## Security Notes

- This script only checks public registration status
- It cannot access private messages or account data
- Requires your own Telegram API credentials
- Follows Telegram's Terms of Service
- Use responsibly and legally

## Troubleshooting

### "Missing required environment variables"
Make sure your `.env` file is properly configured with all three values.

### "Flood wait detected"
Telegram is rate-limiting your requests. Wait longer or increase delay with `-d` flag.

### "Failed to initialize Telegram client"
Check your API credentials and internet connection.

## Legal Disclaimer

This tool is for educational and legitimate security research purposes only. Users are responsible for complying with applicable laws and Telegram's Terms of Service. Do not use for unauthorized access or harassment.

## License

MIT License - see LICENSE file for details.