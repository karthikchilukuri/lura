# AURA AI Assistant

AURA is a local AI voice assistant built in Python.

## Setup

Clone the repository

git clone https://github.com/yourusername/AURA-ai-assistant.git

cd AURA-ai-assistant

Create virtual environment

python -m venv aura_env

Activate environment

Windows:
aura_env\Scripts\activate

Install dependencies

pip install -r requirements.txt

Download voice model

Download these files:

en_US-lessac-medium.onnx
en_US-lessac-medium.onnx.json

from:
https://huggingface.co/rhasspy/piper-voices

Place them in:

voices/

Run AURA

python main.py
