# LlamaIndex RAG System

A powerful Retrieval-Augmented Generation (RAG) system built with LlamaIndex and OpenAI that enables intelligent document querying through natural language.

## 🚀 Features

- **Smart Document Analysis**: Upload any text documents and get AI-powered insights
- **Natural Language Queries**: Ask questions in plain English about your documents
- **OpenAI Integration**: Powered by GPT-4o and text-embedding-ada-002
- **Automatic Document Processing**: Supports multiple file formats with intelligent chunking
- **Interactive CLI**: User-friendly command-line interface
- **Rate Limit Protection**: Built-in handling for API rate limits
- **Secure Configuration**: Environment-based API key management

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API account with access to:
  - GPT-4o (or GPT-3.5-turbo)
  - text-embedding-ada-002 embedding model

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Lamaindex-Copy
```

### 2. Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure OpenAI API Key
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

> **Note**: Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)

### 5. Add Your Documents
- Create a `data/` folder in the project root
- Place your documents (TXT, PDF, etc.) in the `data/` folder
- If no documents are added, a sample document will be created automatically

## 🎯 Usage

### Start the Application
```bash
python main.py
```

### Interactive Session Example
```
🤖 RAG System Ready! Ask questions about your documents.
Type 'quit' or 'exit' to stop.

❓ Your question: What is the main topic of this document?
💡 Answer: The document discusses LlamaIndex RAG System implementation...

❓ Your question: How does vector embedding work?
💡 Answer: Vector embeddings convert text into numerical representations...

❓ Your question: quit
Goodbye!
```

### Available Commands
- Ask any question about your documents
- Type `quit`, `exit`, or `q` to stop
- Press Enter to skip a question

## 📁 Project Structure
```
Lamaindex-Copy/
├── main.py              # Main application entry point
├── requirements.txt     # Python dependencies
├── .env                 # OpenAI API key (create this)
├── .env.example         # Environment template
├── .gitignore          # Git ignore rules
├── data/               # Your documents folder
│   └── sample.txt      # Auto-generated sample (if no docs)
└── README.md           # This documentation
```

## 🔧 Configuration

### Environment Variables
| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key | Yes |

### Model Configuration
- **LLM**: GPT-4o (configurable in main.py)
- **Embeddings**: text-embedding-ada-002
- **Chunk Size**: 256 tokens with 20 token overlap
- **Similarity Search**: Top 3 most relevant chunks

## 🚨 Troubleshooting

### Common Issues

**Rate Limit Errors (429)**
```
Rate limit reached. Please wait 60 seconds and try again.
```
- Wait 60 seconds before retrying
- Consider upgrading your OpenAI plan
- The app includes automatic rate limiting

**Missing Dependencies**
```bash
pip install -r requirements.txt
```

**API Key Issues**
- Ensure `.env` file exists in project root
- Verify your OpenAI API key is valid
- Check your OpenAI account has sufficient credits

**No Documents Found**
- Add documents to the `data/` folder
- Supported formats: TXT, PDF, and other text files
- A sample document will be created if folder is empty

## 🔒 Security

- API keys are stored in `.env` file (excluded from git)
- Use `.env.example` as a template
- Never commit real API keys to version control

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source. Please check the license file for details.

## 🆘 Support

If you encounter issues:
1. Check the troubleshooting section
2. Verify your OpenAI API key and credits
3. Ensure all dependencies are installed
4. Check the console output for specific error messages

---

**Built with ❤️ using LlamaIndex and OpenAI**