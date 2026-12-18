# RoleGuide

RoleGuide is a Java full-stack career guidance application for students. It helps students explore career roles, learn required skills, track progress and practise interviews using AI.

## Features

- 24 career roadmaps with detailed topics and subtopics.
- Student profiles, skill matching and career recommendations.
- Learning progress tracking.
- 216 project ideas grouped by difficulty.
- Gemini AI interview questions, answer evaluation and feedback.

## Technologies

| Layer | Technologies |
| --- | --- |
| Frontend | HTML, CSS, JavaScript |
| Backend | Java, HTTP APIs |
| Storage | Local files or MySQL using JDBC |
| AI | Google Gemini API |

## Project Structure

```
RoleGuide/
├── src/
│   ├── frontend/
│   └── backend/
├── README.md
├── run.cmd
└── run-ai.cmd
```

## How to Run

Install JDK 17 or above. Open CMD in the RoleGuide folder.

Normal mode:

```cmd
run.cmd
```

AI interview mode:

```cmd
run-ai.cmd
```

Enter your Gemini API key when prompted. Keep the key private and never commit it to GitHub.

Open http://localhost:8080. Press Ctrl+C to stop the server.

Optional MySQL mode (start MySQL first):

```cmd
src\backend\scripts\run-mysql.cmd
```

If you are moving from an older local version, copy the old `local-data` folder into `src/` before starting. The source folder contains Git ignore rules for generated files and local account data.

The roadmap layout is independently implemented and inspired by roadmap.sh.
