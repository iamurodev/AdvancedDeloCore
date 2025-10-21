📈 MT4 Email Signal Processor & Telegram Notifier
Description:
This project automates the processing of trading signals received via email from MT4 (MetaTrader 4). It extracts relevant data, stores it in a PostgreSQL database, and analyzes the signals based on predefined conditions. If all conditions are met, the system automatically notifies users via a Telegram bot.

🔹 Key Features:
✅ Email Processing – Reads trading signals from an email inbox in real-time.
✅ Database Storage – Saves extracted signals into a PostgreSQL database for analysis.
✅ Signal Analysis – Checks if trading conditions are met before sending notifications.
✅ Telegram Notifications – Sends alerts to bot users when signals match the criteria.
✅ Fully Automated – Runs in the background, ensuring efficient and timely processing.

🔧 Tech Stack:
Python (for automation & processing)
PostgreSQL (for storing & analyzing signals)
Gmail API (for fetching trading emails)
Aiogram (for Telegram bot integration)
🚀 Future Enhancements:
Advanced filtering & custom alert settings
Support for multiple trading strategies
Web interface for monitoring signals
