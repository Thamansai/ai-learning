NEURON 6  /  AI ENGINEERING

Extract the package first. Open Neuron6.html in a modern desktop browser for standalone study.
For local AI on Windows, use Start-Neuron.cmd with Python 3 installed. You can also run python start.py.
Keep the terminal open. Stop the local server with Ctrl+C. The address is http://127.0.0.1:8136/.

Choose Mentor, Local AI, Find installed models. Ollama must already be running with an installed text model.
Check the model name before asking. The built-in guide uses keyword matching and study hints.
The local bridge accepts requests only from this site on loopback and only forwards to local Ollama.
No API key is required. Keep personal or confidential content out of prompts.

Try Model lab, Train model, Predict. To classify trips, choose Late or on time.
CSV files need headers and 10 to 5000 rows. The final 20 percent is held out.
Exported weights use z = (x - means) / scales. weights[0] is the intercept.
For logistic regression apply sigmoid to the resulting linear score.

The Python runner uses Pyodide from jsDelivr. Text PDF import uses PDF.js from jsDelivr.
Videos, live feeds, external tools and these browser runtimes need internet access.
Only run code you trust. A browser worker is not a security sandbox.
Progress belongs to the browser and address you use. Keep using the same address.
Use Progress to export your data. CSV contents and model weights are not stored automatically.
The source folder contains the editable web app. The launcher serves the bundled HTML.
