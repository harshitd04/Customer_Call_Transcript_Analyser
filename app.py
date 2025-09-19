import os
import csv
from datetime import datetime
from flask import Flask, request, render_template, jsonify
from groq import Groq
from dotenv import load_dotenv

app = Flask(__name__)
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv('GROQ_API_KEY'))

def analyze_transcript_with_groq(transcript):
    """
    Use Groq API to analyze the transcript and extract summary and sentiment
    
    Args:
        transcript (str): The customer call transcript to analyze
        
    Returns:
        tuple: (summary, sentiment) - Analysis results from Groq API
        
    Raises:
        Exception: If there's an error with the Groq API call
    """
    try:
        # Summarize the conversation
        summary_response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a customer service analyst. Summarize customer call transcripts in 2-3 clear, concise sentences focusing on the key issues and outcomes."
                },
                {
                    "role": "user",
                    "content": f"Please summarize this customer call transcript in 2-3 sentences:\n\n{transcript}"
                }
            ],
            model="llama-3.3-70b-versatile",  
            max_tokens=150,
            temperature=0.3
        )
        
        # Extract sentiment
        sentiment_response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a sentiment analyzer. Analyze customer call transcripts and classify "
                    "the overall customer sentiment as exactly one of: 'Positive', 'Neutral', or 'Negative'. "
                    "Only respond with the single word."
                },
                {
                    "role": "user",
                    "content": f"What is the customer's sentiment in this transcript? Respond with only 'Positive', 'Neutral', or 'Negative':\n\n{transcript}"
                }
            ],
            model="llama-3.3-70b-versatile",
            max_tokens=15,
            temperature=0.1
        )
        
        summary = summary_response.choices[0].message.content.strip()
        sentiment = sentiment_response.choices[0].message.content.strip()
        
        return summary, sentiment
        
    except Exception as e:
        raise Exception(f"Error with Groq API: {str(e)}")

def save_to_csv(transcript, summary, sentiment, filename="call_analysis.csv"):
    """
    Save the analysis results to a CSV file
    
    Args:
        transcript (str): Original transcript text
        summary (str): Generated summary
        sentiment (str): Detected sentiment
        filename (str): Output CSV filename
    """
    # Check if file exists to determine if we need headers
    file_exists = os.path.exists(filename)
    
    with open(filename, 'a', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Timestamp', 'Transcript', 'Summary', 'Sentiment']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        # Write header if file doesn't exist
        if not file_exists:
            writer.writeheader()
        
        # Write the data
        writer.writerow({
            'Timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'Transcript': transcript,
            'Summary': summary,
            'Sentiment': sentiment
        })

@app.route('/')
def home():
    """Render the main page with the form"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Handle transcript analysis via web form"""
    try:
        transcript = request.form.get('transcript', '').strip()
        
        if not transcript:
            return render_template('index.html', error="Please enter a transcript to analyze.")
        
        # Log analysis start
        print(f"\n{'='*50}")
        print("ANALYZING TRANSCRIPT...")
        print(f"{'='*50}")
        print(f"Original Transcript:\n{transcript}")
        
        # Analyze with Groq
        summary, sentiment = analyze_transcript_with_groq(transcript)
        
        print(f"\nSummary: {summary}")
        print(f"Sentiment: {sentiment}")
        
        # Save to CSV
        save_to_csv(transcript, summary, sentiment)
        print(f"\nResults saved to call_analysis.csv")
        print(f"{'='*50}")
        
        result = {
            'summary': summary,
            'sentiment': sentiment
        }
        
        return render_template('index.html', result=result)
        
    except Exception as e:
        error_message = f"An error occurred: {str(e)}"
        print(f"ERROR: {error_message}")
        return render_template('index.html', error=error_message)

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """API endpoint for programmatic access"""
    try:
        data = request.get_json()
        transcript = data.get('transcript', '').strip()
        
        if not transcript:
            return jsonify({'error': 'Transcript is required'}), 400
        
        summary, sentiment = analyze_transcript_with_groq(transcript)
        save_to_csv(transcript, summary, sentiment)
        
        return jsonify({
            'transcript': transcript,
            'summary': summary,
            'sentiment': sentiment,
            'status': 'success'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health_check():
    """Health check endpoint for monitoring"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

def validate_environment():
    """Validate required environment variables"""
    api_key = os.getenv('GROQ_API_KEY')
    if not api_key:
        print("WARNING: GROQ_API_KEY not found in environment variables!")
        print("Set it with: export GROQ_API_KEY='your_api_key_here'")
        print("Get your API key from: https://console.groq.com/keys")
        return False
    return True

def main():
    """Main function to run the application"""
    print("Starting Customer Call Transcript Analyzer...")
    print("Server will be available at: http://localhost:5000")
    print("API endpoint available at: http://localhost:5000/api/analyze")
    print("Results will be saved to: call_analysis.csv")
    print("-" * 50)
    
    # Validate environment
    if not validate_environment():
        print("Please set the required environment variables before running the application.")
        return
    
    # Run the Flask application
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    main()