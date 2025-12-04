# LlamaIndex RAG System with Azure OpenAI

A complete Retrieval-Augmented Generation (RAG) system using LlamaIndex and Azure OpenAI for intelligent document querying.

## Prerequisites

- Python 3.8+
- Azure OpenAI account with deployed models:
  - GPT-4o (or GPT-3.5-turbo)
  - text-embedding-ada-002

## Setup Instructions

### 1. Clone and Navigate
```bash
cd Lamaindex
```

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```
**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables
Create a `.env` file with your Azure OpenAI credentials:
```env
OPENAI_API_KEY=your_azure_openai_api_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

### 6. Add Your Documents
- Place your documents (PDF, TXT, etc.) in the `data/` folder
- If no documents are provided, a sample document will be created automatically

## Usage

### Run the Application
```bash
python main.py
```

### Expected Output
```
Creating index... (this may take a moment due to rate limits)
[Your document analysis and response will appear here]
```

## Troubleshooting

### Rate Limit Error (429)
If you encounter rate limit errors:
- Wait 60 seconds and try again
- Consider upgrading your Azure OpenAI pricing tier
- The application includes automatic rate limiting to minimize this issue

### Missing Dependencies
```bash
pip install -r requirements.txt
```

### Environment Variables Not Found
Ensure your `.env` file is in the project root with correct Azure OpenAI credentials.

## Project Structure
```
Lamaindex/
├── main.py              # Main RAG application
├── requirements.txt     # Python dependencies
├── .env                # Azure OpenAI credentials
├── data/               # Your documents folder
└── README.md           # This file
```

## Features

- **Azure OpenAI Integration**: Uses GPT-4o for responses and Ada-002 for embeddings
- **Rate Limit Handling**: Automatic delays and error handling
- **Document Processing**: Supports multiple file formats
- **Intelligent Querying**: Ask questions about your documents
- **Easy Setup**: Simple configuration and usage

## Quick Start Example

1. **Setup environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Add credentials to .env file**

3. **Run:**
   ```bash
   python main.py
   ```

4. **Success!** Your RAG system will analyze documents and provide intelligent responses.