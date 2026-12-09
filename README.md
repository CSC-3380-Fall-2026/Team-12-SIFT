# SIFT : Team 12
# Members
- Project Manager: Sam Adler (Aucious1)
- Communications Lead: John Mason Ramirez (Static176)
- Git Master: Aditya Baisakh (AdityaB2007)
- Design Lead: Morgan Solis (msoli11)
- Quality Assurance Tester: Madeline Broussard (mbro469)

# About Our Software

<b>SIFT</b> is a visual note-taking web app that brings text and images together in a single organized workspace. Built with React, TypeScript, FastAPI, and PostgreSQL, this app allows users to create accounts, manage corkboard-style workspaces, and handle text notes, images, and PDF files as draggable, resizable pins. Within each workspace, users can also sketch and erase markups directly on the board, make Quick Notes, and run text extraction on uploaded images and PDFs to generate new note pins. Our goal is to make note-taking a more visual, flexible, and organized experience for students, rather than plain lumps of text.

## Platforms Tested on
- MacOS
- Windows
# Important Links
- [Kanban Board](https://team-12-sift.atlassian.net/jira/software/projects/SIFT/boards/1) \
- [Designs](https://www.figma.com/design/mdFBcEATp1xZB7UNB1WiUA/SIFT-Prototype-Design?node-id=0-1&p=f&t=V6kU8jxAU6t2uI0s-0) \
- [Code Standards]()

# How to Run Dev and Test Environment

## Dependencies
- Git `2.51.0` (any recent Git 2.x)
- Python `3.13.5` (3.11 or newer)
- Node.js `22.20.0` with npm `10.9.3`
- PostgreSQL `18.6` (14 or newer, with `psql`)
- An OCR.space free API key (for image and PDF text extraction)

Backend Python packages (`backend/requirements.txt`):

| Package | Version | Purpose |
| --- | --- | --- |
| fastapi | 0.128.0 | REST API backend framework |
| uvicorn[standard] | 0.40.0 | ASGI web server |
| psycopg[binary] | 3.3.6 | PostgreSQL database driver |
| pydantic[email] | 2.12.5 | data models and email validation |
| pwdlib[argon2] | 0.3.1 | password hashing |
| python-dotenv | 1.2.3 | reading the `.env` file |
| python-multipart | 0.0.22 | handling file uploads |
| httpx | 0.28.1 | OCR.space API calls and FastAPI tests |
| PyJWT | 2.12.1 | JWT authentication tokens |
| pytest | 9.2.0 | backend unit and API tests |

Frontend packages (`frontend/package.json`):

| Package | Version | Purpose |
| --- | --- | --- |
| react | ^19.2.8 | frontend UI library |
| react-dom | ^19.2.8 | React DOM rendering |
| react-router-dom | ^7.18.4 | page routing |
| lucide-react | ^1.67.0 | workspace toolbar icons |
| vite | ^8.3.0 | frontend dev server and build tool |
| typescript | ~6.0.2 | static typing |
| eslint | ^10.10.0 | code linting |

### Downloading Dependencies
- Git: https://git-scm.com/install/
- Python: https://www.python.org/downloads/
- Node.js (includes npm): https://nodejs.org/en/download
- PostgreSQL: https://www.postgresql.org/download/
- OCR.space Free API Key: https://ocr.space/ocrapi/freekey

Everything else is installed with `pip` and `npm` by the commands below. No paid IDE extensions required.

## Commands
Describe how the commands and process to launch the project on the main branch in such a way that anyone working on the project knows how to check the affects of any code they add.

```sh
Example terminal command syntax
```

It is very common in these sections to see code in peculiar boxes to help them stand out. Check the markdown section of the Project Specifications to see how to add more / customize these.

```python
def code_highlight_example(m: int, m: float, s: str) -> str:
	return s + str(n*m)
```

```java
public static void main(String[] args){
	System.out.println("Hello, World!");
}
```

```c#
static void Main(){
	Console.WriteLine("Hello, World!");
}
```
