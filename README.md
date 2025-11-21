# Markdown Note-taking API

Lightweight Django backend for storing notes written in Markdown, rendering them to HTML, and attaching files.

**Repository:** `Markdown-Note-taking-API`

**Key points:**
- Stores notes with `title`, `markdown_content`, `html_content`, and optional `attachment`.
- Uses Django (and typically Django REST Framework) to expose CRUD endpoints for notes.
- Attachments are saved to `attachments/` (see `attachment` field on the `Notes` model).

## Features

- Markdown -> HTML rendering on save
- File attachments for notes (stored under `attachments/`)
- Simple, RESTful endpoints for creating, reading, updating and deleting notes

## Tech stack

- Python 3.x
- Django
- (Optional) Django REST Framework for API views/serializers

## Quickstart (Development)

Prerequisites:

- Python 3.8+ installed
- `pip` available

1. Clone the repo

```bash
git clone <your-repo-url>
cd "Markdown-Note-taking-API"
```

2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Configure database and run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

5. Run the development server

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` (or your configured host/port).

## Simple API overview

This project exposes RESTful endpoints to manage notes. By default there is no authentication configured in this repository; add auth as needed.

- List notes: `GET /notes/`
- Create note: `POST /notes/` (accepts JSON or `multipart/form-data` for file uploads)
- Retrieve note: `GET /notes/{id}/`
- Update note: `PUT/PATCH /notes/{id}/`
- Delete note: `DELETE /notes/{id}/`
- (Optional) Render-only endpoint: `GET /notes/{id}/render/` — returns the `html_content` only

Note model fields (from `Note/models.py`):

- `title` (string)
- `markdown_content` (text)
- `html_content` (text)
- `attachment` (file, optional)

### Example: list notes

```bash
curl -s http://127.0.0.1:8000/notes/ | jq
```

### Example: create note (JSON)

```bash
curl -X POST http://127.0.0.1:8000/notes/ \
	-H "Content-Type: application/json" \
	-d '{"title":"My Note","markdown_content":"# Hello\nSome **markdown** content."}'
```

### Example: create note with attachment (multipart)

```bash
curl -X POST http://127.0.0.1:8000/notes/ \
	-F "title=Note with file" \
	-F "markdown_content=Some markdown here" \
	-F "attachment=@/path/to/file.png"
```

### Example: retrieve rendered HTML only

```bash
curl http://127.0.0.1:8000/notes/1/render/
```

## Development notes

- Attachments are saved in the `attachments/` directory in the project root (see `MEDIA_ROOT` in settings). Adjust `MEDIA_ROOT`/`MEDIA_URL` for production.
- If you add authentication, protect endpoints and attachments appropriately.
- Consider adding pagination and filtering for `GET /notes/` if you expect many notes.

## Tests

If the project contains tests, run them with:

```bash
python manage.py test
```

## Contributing

Contributions are welcome. Typical workflow:

1. Fork the repository
2. Create a feature branch
3. Add tests for new behavior
4. Open a pull request with a clear description

## License

This repository does not include a license file by default. Add a `LICENSE` file if you intend to make this project public under a specific license.

## Questions / Contact

Open an issue in this repository or contact the maintainer for help.

