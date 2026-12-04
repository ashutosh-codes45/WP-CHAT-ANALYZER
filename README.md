# WP-CHAT-ANALYZER
Analyze your WhatsApp chat history with ease.

Description:
WP-CHAT-ANALYZER is a Python-based tool designed to help users gain insights from their WhatsApp chat logs. It provides a simple yet powerful way to analyze conversations, identify trends, and visualize communication patterns. This tool is ideal for individuals who want to understand their messaging habits or for researchers studying communication data.

Features:
*   Read and parse WhatsApp chat export files.
*   Generate statistics on message frequency, word count, and active participants.
*   Visualize chat data with insightful charts and graphs.
*   Identify frequently used words and emojis.
*   Supports multiple chat export formats.

Installation:
```bash
pip install wp-chat-analyzer
```

Quick start / Usage:
```python
from wp_chat_analyzer import ChatAnalyzer

# Assuming you have a WhatsApp chat export file named 'chat.txt'
analyzer = ChatAnalyzer('chat.txt')
analyzer.analyze()
analyzer.plot_message_frequency()
```

## Contributing

Contributions, bug reports, and feature suggestions are welcome. Feel free to open an issue or submit a pull request to improve the project.

