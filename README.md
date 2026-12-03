# Digital Forensics Law Assistant
 
## Project Overview

Our project is titled The Digital Forensics Law Assistant; it is a tool designed to assist digital forensic investigators in their process of analysis. This tool aims to make the process of digital forensics easier, and more streamlined. In specific our tool through the utilization of artificial intelligence helps analyze investigator-entered case descriptions, by extracting key facts such as crime type, technology used and evidence type. The tool also provides the investigators with evidence consideration, and arguably most important displays digital forensic laws that are relevant/applicable to the entered case. The laws displayed come from a SQLite database we created to ensure that the AI model would not hallucinate laws that either don't exist or are irrelevant to digital forensics.  The case descriptions of course must be related to digital forensics, cybercrime, or privacy violations, they also must be over 20 words, otherwise the user will see an error informing them their case is either too vague or unrelated, to ensure quality and accurate responses. 
 
## Features
- AI-powered case analysis
- Automated fact extraction
- Federal and state law matching
- Legal citation display
- Evidence handling recommendations
- Investigation report generation
 
## Technology Stack
 
### Frontend
- Streamlit
 
### Backend
- Python
 
### AI
- Ollama
 
### Database
- SQLite
 
### Version Control
- GitHub
 
## Project Workflow
 
Investigator → Streamlit Interface → AI Analysis → Law Database Search → Results Display

 
## Setup Instructions 

 The setup is relatively simple and easy, most importantly it is completely free, 
  - First step is to clone this repository
     - git clone https://github.com/Qskilli/IT_360_Project.git
  - Enter the directory 
     - cd IT_360_Project

### Prerequisites 

#### Before running this project ensure, you have: 
     Python-3.10 or higher
     Git
     Access to the ISU Ollama server (Llama 3.1 model) 
     Valid OLLAMA_API_KEY
     
### Installation 
#### Install the requried Python packages:
    pip install -r requirments.txt 
### Configuration 
#### Create a .env file using .env.example and provide your API key:
   - OLLAMA_API_KEY=YOUR_API_KEY_HERE
   - OLLAMA_BASE_URL=http://sushi.it.ilstu.edu:8080
   - OLLAMA_MODEL=llama3.1:latest
### How to Run the tool 
    python -m streamlit run frontend/app.py
### Using the tool 
   - Once the application is running open the browser and insert your case description in the text box and press analyze, after it finishes proccessing the case descriptions the results will be displayed below
   - Sample prompts can be found in the data folder 
 
## Future Enhancements
 
- Additional state law support
- Improved law matching accuracy
- PDF report generation
- User authentication

  ## Team Members
 
Dylan Styczen, Ashley DiDomenico, Quinn Killian
