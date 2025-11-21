# 📝 Secure Markdown Note-taking API
## Project Overview
This is the backend API for a robust note-taking application, built using Django and Django Rest Framework (DRF). The core functionality revolves around securely storing user notes written in Markdown format, converting them instantly to HTML for efficient consumption, and handling secure file attachments.

This project was developed to demonstrate advanced DRF skills, particularly in file management, data serialization customization, and third-party service integration (like grammar checking).

## Features
Markdown to HTML Conversion: Automatically converts markdown_content to html_content on save/update, improving read performance.

Secure File Uploads: Supports file attachments via multipart/form-data requests, integrated directly into the Note resource.

Storage Safety: Implements a strategy (e.g., UUID-based renaming) to prevent filename collisions and secure uploaded assets.

Grammar Checking Endpoint: A custom endpoint for performing grammar and spell checks on the note's content (requires integration with a third-party service like LanguageTool).

Dedicated Rendering: A specific endpoint to retrieve only the pre-rendered HTML content for quick display on client applications.



# Getting Started

## Clone the repository
git clone [YOUR-REPO-URL]
cd [YOUR-PROJECT-DIRECTORY]

# Create and activate the virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows, use: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# 3. Database Setup
## Run migrations to create the necessary database schema:

python manage.py makemigrations
python manage.py migrate


# 4. Running the Server
## Start the Django development server:

python manage.py runserver

# 📎 API Endpoints
## All endpoints are prefixed with /api/ (or whatever you configured in your urls.py).


/notes/	POST	Create a new Note. Accepts markdown_content and optional attachment (as multipart/form-data).
/notes/	GET	Retrieve a list of all Notes.
/notes/{id}/	GET	Retrieve a specific Note (including markdown_content and html_content).
/notes/{id}/render/	GET	Custom: Retrieve only the pre-generated html_content for immediate display.
/notes/{id}/grammar_check/	POST	Custom: Checks the grammar of the note's content and returns suggestions.
/notes/{id}/	PUT/PATCH	Update an existing Note.
/notes/{id}/	DELETE	Delete a Note.