from dotenv import load_dotenv
import os
import requests
from collections import Counter
from datetime import datetime

load_dotenv()

BASE_URL: str = os.getenv("BASE_URL") or ""
API_TOKEN: str = os.getenv("API_TOKEN") or ""

if not BASE_URL or not API_TOKEN:
    raise ValueError("BASE_URL or API_TOKEN is missing in .env")


def show_urgent_tickets(tickets):
    print("\nUrgent tickets:")

    for ticket in tickets:
        if ticket["priority"] == "urgent":
            print(ticket["id"], ticket["title"])


def show_statistics(tickets):
    priorities = Counter(ticket["priority"] for ticket in tickets)

    print("\nTickets by priority:")

    for priority, count in priorities.items():
        print(priority, count)


def search_tickets(tickets, search_word):
    print(f"\nTickets containing '{search_word}':")

    for ticket in tickets:
        if (
            search_word.lower() in ticket["title"].lower()
            or search_word.lower() in ticket["description"].lower()
        ):
            print(ticket["id"], ticket["title"])


def filter_by_priority(tickets, priority_filter):
    priority_filter = priority_filter.lower()

    if priority_filter not in ["urgent", "high", "medium", "low"]:
        print("Invalid priority. Please enter urgent, high, medium or low.")
    else:
        print(f"\nTickets with priority '{priority_filter}':")

        for ticket in tickets:
            if ticket["priority"] == priority_filter:
                print(ticket["id"], ticket["title"])


def save_report(report_text):
    with open("api_report.txt", "w", encoding="utf-8") as file:
        file.write(report_text)


def main():

    try:
        home_response = requests.get(BASE_URL, timeout=10)
    except requests.exceptions.Timeout:
        print("API server did not respond in time")
        return
    except requests.exceptions.ConnectionError:
        print("Cannot connect to API server")
        return

    if home_response.status_code != 200:
        print("API is not available")
        return

    print("API is available")

    try:
        tickets_response = requests.get(
            f"{BASE_URL}/tickets", headers={"token": API_TOKEN}, timeout=10
        )

        tickets_response.raise_for_status()

    except requests.exceptions.Timeout:
        print("API request timed out")
        return

    except requests.exceptions.ConnectionError:
        print("Cannot connect to API server")
        return

    except requests.exceptions.HTTPError as error:
        print("API error:", error)
        return

    tickets = tickets_response.json()

    urgent_count = sum(1 for ticket in tickets if ticket["priority"] == "urgent")

    report_lines = [
        "SupportDesk API report",
        f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "API is available",
        f"Total tickets: {len(tickets)}",
        "",
        f"Urgent tickets: {urgent_count}",
        "Tickets:",
    ]

    for ticket in tickets:
        print(ticket["id"], ticket["title"], ticket["priority"])

        report_lines.append(
            f"ID: {ticket['id']} | Title: {ticket['title']} | Priority: {ticket['priority']}"
        )

    show_statistics(tickets)

    priorities = Counter(ticket["priority"] for ticket in tickets)

    report_lines.append("")
    report_lines.append("Tickets by priority:")

    for priority, count in priorities.items():
        report_lines.append(f"{priority}: {count}")

    show_urgent_tickets(tickets)

    report_lines.append("")
    report_lines.append("Urgent tickets:")

    for ticket in tickets:
        if ticket["priority"] == "urgent":
            report_lines.append(f"ID: {ticket['id']} | Title: {ticket['title']}")

    search_word = input("Enter a keyword to search: ")

    search_tickets(tickets, search_word)

    priority_filter = input("\nEnter priority to filter (urgent/high/medium/low): ")

    filter_by_priority(tickets, priority_filter)

    save_report("\n".join(report_lines))
    print("\nReport saved successfully")


if __name__ == "__main__":
    main()
