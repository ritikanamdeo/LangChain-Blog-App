Project Setup Instructions
Overview

This project uses Python 3.10, Streamlit, and Conda for environment management.
Follow the steps below to set up and run the application successfully.

Requirements

Before starting, ensure the following are installed:

Anaconda: https://www.anaconda.com/products/distribution

Visual Studio Code: https://code.visualstudio.com/

Installation Guide
1. Install Anaconda

Download and install Anaconda:
https://www.anaconda.com/products/distribution

Check "Add Anaconda to PATH" if prompted.

2. Install Visual Studio Code

Download and install VS Code:
https://code.visualstudio.com/

Then install:

Python extension

3. Open a Terminal
Operating System	Terminal
Windows	Anaconda Prompt
macOS	Terminal
Linux	Terminal
4. Create and Activate a Conda Environment
Create an environment with Python 3.10
conda create -p venv python==3.10

Type y to confirm.

Activate the environment
conda activate venv./


Alternative for Windows PowerShell:

conda activate ./venv

5. Install Dependencies

Ensure you are in the project directory where requirements.txt is located.

pip install -r requirements.txt

6. Verify Installation

Check Python version:

python --version


List installed packages:

pip list

Run the Application

Run the Streamlit app:

streamlit run app1.py

After the UI opens:

Paste your GROQ API key into the input field.

Paste a YouTube video link or URL of a website into the input field.

Click the process/submit button to run the app.