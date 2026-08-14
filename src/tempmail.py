import string
import random
import re


from colorama import Fore

import requests


from src.domain import get_domains, baseurl


def read_message(token, message_id):
    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = requests.get(
        f"{baseurl}/messages/{message_id}",
        headers=headers
    )

    response.raise_for_status()

    return response.json()



def extractotp(text):
    match = re.search(r"\b\d{6}\b",text)
    if match:
        print("OTP FOUND: ",match.group())



def tempmail():
    tmail = "".join(
        random.choices(
            string.ascii_lowercase + string.digits,
            k=8
        )
    )

    domain = get_domains()

    username = f"{tmail}@{domain}"


    password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    data={"address": username, "password": password}
    response = requests.post(
        f"{baseurl}/accounts" ,
        json=data)
    response.raise_for_status()
    accounts = response.json()
    print (Fore.LIGHTCYAN_EX + "EMAIL: ",username)
    print(Fore.CYAN + "PASSWORD: ",password)
    login_data = {
        "address": username,
        "password": password
    }

    token_response = requests.post(
        f"{baseurl}/token",
        json=login_data
    )




    token_response.raise_for_status()

    token = token_response.json()["token"]


    headers = {"Authorization": f"Bearer {token}"}
    inbox = requests.get(
        f"{baseurl}/messages",

        headers=headers
    )

    inbox.raise_for_status()
    messages = inbox.json()["hydra:member"]
    print()
    print(Fore.CYAN + "╔══════════════════════════════════════════════════╗")
    print(Fore.CYAN + "║" + Fore.WHITE + "                 TEMPORA MAILBOX                  " + Fore.CYAN + "║")
    print(Fore.CYAN + "╚══════════════════════════════════════════════════╝")

    print()
    print(Fore.BLUE + "  ┌─[ MAILBOX ]──────────────────────────────────┐")
    print(Fore.BLUE + "  │")
    print(Fore.WHITE + "  │  Email    : " + Fore.CYAN + username)
    print(Fore.WHITE + "  │  Password : " + Fore.CYAN + password)
    print(Fore.BLUE + "  │")
    print(Fore.BLUE + "  └──────────────────────────────────────────────┘")
    print()
    if not messages:
        print(Fore.LIGHTCYAN_EX + "NO MESSAGES YET.")
    else:
        for i, message in enumerate(messages, 1):
            sender = message["from"]["address"]
            subject = message["subject"] or "(No Subject)"

            print(
                Fore.BLUE + "  │  " +
                Fore.CYAN + f"[{i}] " +
                Fore.WHITE + subject
            )
            print(
                Fore.WHITE + "  │      From: " +
                Fore.CYAN + sender
            )
            print(Fore.BLUE + "  │")

        print(Fore.BLUE + "  └──────────────────────────────────────────────┘")
        print()
    while True:
        print()
        print(Fore.CYAN + "[R] Refresh Inbox")
        print(Fore.CYAN + "[O] Open Message")
        print(Fore.WHITE + "[Q] Quit")

        choice = input(
            Fore.CYAN + "\nTEMPORA > " + Fore.WHITE
        ).strip().lower()

        if choice == "r":
            headers = {
                "Authorization": f"Bearer {token}"
            }

            inbox = requests.get(
                f"{baseurl}/messages",
                headers=headers
            )

            inbox.raise_for_status()

            messages = inbox.json()["hydra:member"]



            print()

            if not messages:
                print(Fore.LIGHTCYAN_EX + "NO MESSAGES YET.")

            else:
                print(Fore.BLUE + "  ┌─[ INBOX ]────────────────────────────────────┐")

                for i, message in enumerate(messages, 1):
                    sender = message["from"]["address"]
                    subject = message.get("subject") or "(No Subject)"

                    print(
                        Fore.BLUE + "  │  " +
                        Fore.CYAN + f"[{i}] " +
                        Fore.WHITE + subject
                    )

                    print(
                        Fore.WHITE + "  │      From: " +
                        Fore.CYAN + sender
                    )

                    print(Fore.BLUE + "  │")

                print(
                    Fore.BLUE +
                    "  └──────────────────────────────────────────────┘"
                )
        elif choice == "o":

            if not messages:
                print(Fore.LIGHTCYAN_EX + "\nNO MESSAGES TO OPEN.")
                continue

            try:
                selected = int(
                    input(
                        Fore.CYAN +
                        "\nSelect message: " +
                        Fore.WHITE
                    )
                )

                index = selected - 1

                if 0 <= index < len(messages):

                    message_id = messages[index]["id"]
                    message = read_message(token, message_id)



                    sender = message["from"]["address"]
                    subject = message.get("subject") or "(No Subject)"
                    body = message.get("text") or "(No text content)"
                    extractotp(body)

                    print()
                    print(
                        Fore.CYAN +
                        "╔══════════════════════════════════════════════════╗"
                    )
                    print(
                        Fore.CYAN +
                        "║" +
                        Fore.WHITE +
                        "                    MESSAGE                       " +
                        Fore.CYAN +
                        "║"
                    )
                    print(
                        Fore.CYAN +
                        "╚══════════════════════════════════════════════════╝"
                    )

                    print()
                    print(Fore.WHITE + "From    : " + Fore.CYAN + sender)
                    print(Fore.WHITE + "Subject : " + Fore.CYAN + subject)

                    print()
                    print(
                        Fore.BLUE +
                        "┌─[ BODY ]────────────────────────────────────────┐"
                    )
                    print(Fore.WHITE + "│ " + body)
                    print(
                        Fore.BLUE +
                        "└─────────────────────────────────────────────────┘"
                    )

                else:
                    print(Fore.RED + "\n[!] Invalid message number.")

            except ValueError:
                print(Fore.RED + "\n[!] Enter a valid number.")
        elif choice == "q":
            print(Fore.CYAN + "\nClosing TEMPORA...")
            break


        else:
            print(Fore.RED + "[!] Invalid option.")



    return accounts

