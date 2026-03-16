from telethon import TelegramClient, errors
from telethon.tl.types import InputPhoneContact
from telethon.tl.functions.contacts import ImportContactsRequest, DeleteContactsRequest
from dotenv import load_dotenv


load_dotenv()
import os
import argparse
import time
import random
API_ID = os.getenv("API_ID")
API_HASH = os.getenv("API_HASH")
PHONE_NUMBER = os.getenv("PHONE_NUMBER")

# Validate environment variables
if not all([API_ID, API_HASH, PHONE_NUMBER]):
    missing = [var for var in ["API_ID", "API_HASH", "PHONE_NUMBER"] if not os.getenv(var)]
    raise ValueError(f"Missing required environment variables: {', '.join(missing)}")

API_ID = int(API_ID)


def check_phone(client, phone):
    # Basic phone number validation
    if not phone or not isinstance(phone, str):
        return {"error": "Invalid phone number format"}
    
    # Remove any non-digit characters except +
    clean_phone = ''.join(c for c in phone if c.isdigit() or c == '+')
    if not clean_phone or len(clean_phone.replace('+', '')) < 10:
        return {"error": "Phone number too short"}
    
    contact = InputPhoneContact(
        client_id=random.randint(1, 10**9),
        phone=clean_phone,
        first_name="Check",
        last_name="User"
    )

    try:
        result = client(ImportContactsRequest([contact]))

        if not result.users:
            return {"exists": False}

        user = result.users[0]

        # Clean up contact
        client(DeleteContactsRequest(id=[user.id]))

        return {
            "exists": True,
            "user_id": user.id,
            "username": user.username,
            "first_name": user.first_name,
            "last_name": user.last_name
        }

    except errors.FloodWaitError as e:
        wait_time = min(e.seconds, 300)  # Cap wait time at 5 minutes
        print(f"[!] Flood wait: sleeping {wait_time}s")
        time.sleep(wait_time)
        return {"error": "FLOOD_WAIT", "wait_time": wait_time}

    except errors.RPCError as e:
        return {"error": f"Telegram RPC error: {e.message}"}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}


def main():
    parser = argparse.ArgumentParser(description="Check if phone numbers are registered on Telegram")
    parser.add_argument("-f", "--file", help="File with phone numbers (one per line)")
    parser.add_argument("-d", "--delay", type=int, default=3, help="Delay between requests in seconds (default: 3)")
    args = parser.parse_args()

    phones = []

    if args.file:
        try:
            with open(args.file, 'r') as f:
                phones = [line.strip() for line in f if line.strip()]
                if not phones:
                    print("[!] No phone numbers found in file")
                    return
        except FileNotFoundError:
            print(f"[!] File not found: {args.file}")
            return
        except Exception as e:
            print(f"[!] Error reading file: {e}")
            return
    else:
        input_phones = input("Phone numbers (space separated): ")
        phones = [phone.strip() for phone in input_phones.split() if phone.strip()]
    
    if not phones:
        print("[!] No phone numbers provided")
        return

    print(f"[+] Checking {len(phones)} phone numbers...")
    
    try:
        with TelegramClient(PHONE_NUMBER, API_ID, API_HASH) as client:
            results = {}
            successful_checks = 0
            failed_checks = 0

            for i, phone in enumerate(phones, 1):
                print(f"[+] [{i}/{len(phones)}] Checking {phone}")
                result = check_phone(client, phone)
                results[phone] = result
                
                if "error" in result:
                    failed_checks += 1
                    if result["error"] == "FLOOD_WAIT":
                        print(f"[!] Flood wait detected. Stopping to avoid ban.")
                        break
                else:
                    successful_checks += 1
                
                # Add delay between requests (except for last one)
                if i < len(phones):
                    time.sleep(args.delay)

            print("\n" + "="*50)
            print(f"Results: {successful_checks} successful, {failed_checks} failed")
            print("="*50)
            
            for phone, result in results.items():
                if result.get("exists"):
                    print(f"✓ {phone} -> EXISTS (ID: {result.get('user_id')}, Username: @{result.get('username') or 'N/A'})")
                elif "error" in result:
                    print(f"✗ {phone} -> ERROR: {result['error']}")
                else:
                    print(f"✗ {phone} -> NOT FOUND")
                    
    except Exception as e:
        print(f"[!] Failed to initialize Telegram client: {e}")
        return


if __name__ == "__main__":
    main()
