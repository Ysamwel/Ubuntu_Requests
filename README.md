# Ubuntu Image Fetcher 

> *"I am because we are"* – Ubuntu Philosophy  

##  Description  
This is a Python program that fetches images from the web using the **requests** library.  
It saves them inside a folder called `Fetched_Images`, handles errors respectfully, and follows Ubuntu values of **community, respect, sharing, and practicality**.  

---

## How to Run  

1. Clone this repository:  
   ```bash
   git clone https://github.com/Ysamwel/Ubuntu_Requests.git
   cd Ubuntu_Requests

2. Install dependencies:

   pip install requests


3. Run the script:

    ubuntu_fetcher.py

## Features Implemented

Prompts user for an image URL

Creates Fetched_Images folder if missing

Downloads and saves the image in binary mode

Extracts filename (or generates one if missing)

Handles errors gracefully (network/HTTP issues)

## Extra Challenges

 Handle multiple URLs at once

 Prevent duplicate downloads

 Check HTTP headers before saving

 Ubuntu Principles

Community → Connects to global web resources

Respect → Graceful error handling

Sharing → Organizes images for later use

Practicality → Real-world usefulness