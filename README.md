# WhatsApp Chat Analyzer

A Python-based web application to analyze WhatsApp chat exports and visualize messaging patterns, user activity, and communication statistics using Streamlit.

## Features

- **Chat Preprocessing:** Parses exported WhatsApp chat files using Regular Expressions and Pandas to extract timestamps, usernames, and messages.
- **Chat Statistics:** Calculates total messages, word counts, and media sharing statistics for individual users and the overall conversation.
- **User Activity Analysis:** Identifies the most active users and their percentage contribution to the conversation.
- **Word Cloud:** Generates word clouds to visualize frequently used words in conversations.
- **Most Common Words:** Identifies the 10 most frequently used words in chat messages.
- **Emoji Analysis:** Tracks and displays the most frequently used emojis.
- **Monthly Timeline:** Analyzes messaging activity across months and years.
- **Daily Timeline:** Visualizes message frequency across individual dates.
- **Activity Analysis:** Examines communication patterns by day of the week and month.
- **User Activity Heatmap:** Displays messaging activity across days and hourly periods.
- **Individual & Overall Analysis:** Supports analysis of the entire conversation or a selected participant.

## Tech Stack

- Python
- Streamlit
- Pandas
- Regular Expressions
- Matplotlib
- Seaborn
- WordCloud
- Emoji
- URLExtract

## Installation

Clone the repository:

```bash
git clone https://github.com/ashutosh-codes45/WP-CHAT-ANALYZER.git
cd WP-CHAT-ANALYZER
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Export your WhatsApp conversation as a `.txt` file.
2. Launch the Streamlit application:

```bash
streamlit run app.py
```

3. Upload or select your exported chat file through the application.
4. Choose an individual participant or overall chat analysis.
5. Explore chat statistics, timelines, word clouds, emoji usage, and activity visualizations.

## Example Insights

The analyzer can help explore:

- Who sends the most messages?
- How does messaging activity change over time?
- Which words and emojis are used most frequently?
- On which days and hours are conversations most active?
- How do individual participants contribute to the overall conversation?

## Author

Ashutosh Aloka Kumar Chauhan
