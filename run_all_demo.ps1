# Simple PowerShell script to run the demo (one-liner execution)
# Activate venv first in your PowerShell session: .\.venv\Scripts\Activate.ps1

Write-Host "Starting demo: create topics, start producer, consumer, and run preprocessing"

# Create topics
python .\kafka\create_topics.py

# Start producer in background
Start-Process -NoNewWindow -FilePath python -ArgumentList '.\kafka\producer.py'
# Start consumer in background
Start-Process -NoNewWindow -FilePath python -ArgumentList '.\kafka\consumer.py'
# Run preprocessing
python .\preprocessing\run_preprocess.py

Write-Host "Demo started. Producers/consumers running in background processes. Check their outputs in the terminal or Task Manager."
