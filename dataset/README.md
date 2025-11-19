# Dataset

This directory contains the data used to train and evaluate the chatbot.

## Schema

The dataset is composed of JSON files with the following schema:

- `id`: A unique identifier for the entry.
- `intent`: The intent of the user's query.
- `language`: The language of the query and answer (e.g., "en", "ar").
- `question`: The user's query.
- `answer`: The chatbot's response.
- `tags`: A list of tags related to the query.
- `dialogs`: (Optional) A list of dialog turns for conversational examples.
- `source_doc`: (Optional) The ID of a source document for more detailed information.

## Files

- `faq_small.json`: A small sample of FAQ questions and answers.
- `faq.json`: (Placeholder) A larger set of FAQ questions and answers.
- `dialogs.json`: (Placeholder) A set of conversational dialogs.
- `documents/`: (Placeholder) A directory for longer support documents.
