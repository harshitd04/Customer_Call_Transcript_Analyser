# Customer Call Transcript Analyzer

A professional Flask web application that analyzes customer service call transcripts using the Groq API to generate summaries and detect sentiment.

## Features

- **Web Interface**: Clean, professional UI for transcript analysis
- **API Endpoint**: RESTful API for programmatic access
- **AI Analysis**: Powered by Groq's LLaMA 3.3 70B model
- **CSV Export**: Automatic saving of results with timestamps
- **Professional Design**: Responsive, modern interface
- **Error Handling**: Comprehensive error handling and validation

## Project Structure

```
transcript-analyzer/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.template         # Environment variables template
├── test_api.py           # API testing script
├── README.md             # Project documentation
│
├── templates/
│   └── index.html        # HTML template
│
├── static/
│   └── style.css         # CSS stylesheet
│
└── call_analysis.csv     # Generated output file
```

## Installation & Setup

### 1. Clone or Download Project Files

Create a new directory and save all the provided files in the structure shown above.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

1. Copy `.env.template` to `.env`:
   ```bash
   cp .env.template .env
   ```

2. Edit `.env` and add your Groq API key:
   ```
   GROQ_API_KEY=your_actual_api_key_here
   ```

3. Get your API key from: https://console.groq.com/keys

### 4. Run the Application

```bash
python app.py
```

The application will be available at: http://localhost:5000

## Usage

### Web Interface

1. Open http://localhost:5000 in your browser
2. Paste your customer call transcript in the text area
3. Click "Analyze Transcript"
4. View the summary and sentiment results
5. Results are automatically saved to `call_analysis.csv`

### API Endpoint

**POST** `/api/analyze`

**Request Body:**
```json
{
    "transcript": "Customer: Hi, I was trying to book a slot..."
}
```

**Response:**
```json
{
    "transcript": "Customer: Hi, I was trying to book a slot...",
    "summary": "Customer experienced payment failure during booking...",
    "sentiment": "Negative",
    "status": "success"
}
```

### Test the API

Run the included test script:
```bash
python test_api.py
```

## Sample Transcripts

### Negative Sentiment Example:
```
Customer: This is ridiculous! I've been waiting 3 hours for support and nobody has helped me yet.
Agent: I sincerely apologize for the wait. Let me personally handle your issue right now.
Customer: This is the worst service I've ever experienced. I want my money back!
```

### Positive Sentiment Example:
```
Customer: Hi, I just wanted to say thank you for the excellent service yesterday.
Agent: That's wonderful to hear! I'm glad we could help you.
Customer: Your team went above and beyond. I'm definitely recommending you to my friends.
```

## Output Format

Results are saved to `call_analysis.csv` with the following columns:
- **Timestamp**: When the analysis was performed
- **Transcript**: Original transcript text
- **Summary**: AI-generated 2-3 sentence summary
- **Sentiment**: Detected sentiment (Positive/Neutral/Negative)

## API Endpoints

- `GET /` - Web interface
- `POST /analyze` - Web form submission
- `POST /api/analyze` - API endpoint
- `GET /health` - Health check endpoint

## Technical Details

- **Framework**: Flask 3.0.0
- **AI Model**: Groq LLaMA 3.3 70B Versatile
- **Frontend**: HTML5, CSS3 with responsive design
- **Data Storage**: CSV file with UTF-8 encoding
- **Error Handling**: Comprehensive validation and error reporting

## Video Recording Tips

For your demonstration video:

1. **Show the project structure** - Display all files and folders
2. **Demonstrate setup** - Show environment variable configuration
3. **Run the application** - Start the server and show startup messages
4. **Web interface demo** - Paste sample transcript and analyze
5. **Show results** - Display summary, sentiment, and CSV file
6. **API testing** - Run the test script and show API response
7. **Error handling** - Show what happens with empty input

## Troubleshooting

### Common Issues:

1. **GROQ_API_KEY not found**: Make sure `.env` file is in the root directory with the correct API key
2. **Module not found**: Install dependencies with `pip install -r requirements.txt`
3. **API connection error**: Check your internet connection and API key validity
4. **Port 5000 in use**: Change the port in `app.py` (line with `app.run()`)

### Environment Variables:
```bash
# Linux/Mac
export GROQ_API_KEY=your_key_here

# Windows
set GROQ_API_KEY=your_key_here
```

## License

This project is created for educational purposes as part of an internship application.