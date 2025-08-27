# PAR90 Local Coaching Chat

An AI-powered interactive training chat application for branch managers coaching Customer Service Representatives (CSRs) on reducing PAR90 (Portfolio At Risk 90) in microfinance loan collections.

## Features

- Uses **Ollama** for local large language model inference.
- Provides **fallback simulated responses** if Ollama is unavailable.
- Interactive coaching chat roleplay between branch manager and CSR.
- Easy setup detection and model selection via Streamlit sidebar.
- Persistent chat history in session state.
- Clear feedback on whether AI or fallback responses are used.

## Requirements

- [Ollama](https://ollama.ai) app installed and running locally.
- At least one Ollama model downloaded (e.g., `llama3.2`):


- Python 3.8+ environment.
- Dependencies installed:  
pip install streamlit requests

## Setup and Usage

1. Start the Ollama application on your local machine.
2. Download one or more Ollama models.
3. Run the Streamlit app:  
streamlit run app.py
4. Open the sidebar to enable Ollama and select your model.
5. Enter coaching advice in the chat and interact with the CSR simulator.

## How It Works

- The app sends coaching conversation prompts to Ollama's local inference API.
- If Ollama is unavailable or the model returns no response, the app uses fallback canned responses.
- The conversation history is shown in the main UI with distinct roles for Manager and CSR.
- Users can restart sessions and see which model generated the response.

## Project Structure

- `app.py` - Main application script containing Streamlit UI, Ollama API integration, and fallback logic.

## Future Improvements

- Add real-time coaching feedback scoring.
- Generate actionable training plans based on chat history.
- Support additional AI backends or cloud-hosted models.
- Enhance UI/UX with richer instructional content about PAR90.
- Reduce the time of reply from the model.


Thank you for checking out this local AI coaching app! Feedback and contributions are welcome.
