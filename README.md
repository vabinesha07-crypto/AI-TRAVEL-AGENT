# TripGenie AI – No API Key Version

A beginner-friendly Flask travel planner that runs locally without Gemini, OpenAI, or any API key.

## Features
- Destination suggestions from a local dataset
- Day-wise sample itinerary generation
- Estimated budget breakdown
- Sample accommodation suggestions
- Rule-based travel Q&A chatbot
- SQLite trip history
- Responsive HTML/CSS interface

## Requirements
- Python 3.10 or newer
- VS Code (recommended)
- Internet is not required for the core planner after installing Flask. The optional map uses online map tiles.

## Run on Windows PowerShell
1. Extract this ZIP file.
2. Open the `TripGenie-No-API` folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   ```powershell
   python -m venv venv
   ```
5. Activate it:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, run:
   ```powershell
   Set-ExecutionPolicy -Scope Process RemoteSigned
   ```
   Then activate again.
6. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
7. Start the app:
   ```powershell
   python app.py
   ```
8. Open `http://127.0.0.1:5000` in your browser.

## Important
This is an offline/demo planning engine, not a live travel service. Destination information, hotel examples and prices are sample data. It does not book hotels or transport and does not provide live weather, availability, maps routing or real-time prices. Verify all travel details independently.

## Customize
Edit `data.py` to add destinations, attractions and sample daily cost estimates.
