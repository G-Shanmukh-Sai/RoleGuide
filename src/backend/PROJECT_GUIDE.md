# RoleGuide V7 — Detailed project guide

## AI connectivity patch
This complete distribution includes the revised `backend/src/Interview.java`: HTTP/1.1 transport, retry of transient errors, redacted provider diagnostics, and more tolerant JSON response parsing. Start with `run-ai.cmd`; enter your own private API key if prompted. No key is included. `src\backend\scripts\test-ai.cmd` optionally runs the Java-to-Gemini diagnostic, question generation and evaluation (three live API calls). The default model remains `gemini-3.5-flash-lite`. Stop the previous server and copy its old `local-data` directory into the `src` folder to retain accounts and progress; MySQL tables are unchanged. The V7 connectivity patch is preserved in this reorganized distribution. See the root README for its verification status.


A standalone Java web application with an original roadmap.sh-inspired interactive UI. 24 career roles, 313 main and related topic entries, 4,332 original micro-topic entries and 2,818 new nested lesson entries, grouped role discovery, search, topic branches, resources, project ideas, interview questions, weighted recommendations, skill gaps and saved learning progress.

## Start on Windows (no Eclipse, Maven, Node.js, or Python needed)
1. Extract the ZIP. Open its `RoleGuide` folder (where `run.cmd` is located).
2. In File Explorer's address bar type `cmd` and press Enter.
3. Run `run.cmd`. Java 17+ JDK is required. Your Java 24 JDK should be sufficient; the build targets Java 17.
4. Open `http://localhost:8080` in a browser. Keep the CMD window open. Press Ctrl+C to stop.

Manual commands (equivalent):
```
cd src
mkdir backend\out
javac -encoding UTF-8 --release 17 -d backend\out backend\src\RoleGuide.java backend\src\Interview.java
java -cp backend\out RoleGuide
```

Default storage is local Java properties files in `src/local-data`. Registration, skill profiles, career goals and progress persist across restarts. Accounts are separate from MySQL mode. Do not delete this directory if you want to retain local data. The server binds only to loopback; it is a local educational app, not production hosting software.

## MySQL mode for JFSD submission
Start your existing MySQL server. From the project folder run `src\backend\scripts\run-mysql.cmd`. Enter the MySQL root password when prompted (input is visible in CMD, not persisted by the script). The script downloads Connector/J 9.3.0 from Maven Central on first use, compiles the Java source and runs JDBC mode. Maven is NOT installed or needed. If you already have this driver, place it in `backend/lib/mysql-connector-j-9.3.0.jar`. Use MySQL 8+ and a database account permitted to create tables. Default database is `roleguide`, created if permitted. Three tables `rg2_students`, `rg2_skills`, `rg2_progress` are automatically created. Existing V1 tables are not modified; re-register if you previously used V1. You can create the database manually with `CREATE DATABASE IF NOT EXISTS roleguide;` in Workbench or MySQL CLI. Local and MySQL accounts are not automatically migrated.

Optional CMD settings (only current window):
```
set "DB_USER=root"
set "RG_PORT=8081"
src\backend\scripts\run-mysql.cmd
```
If the server uses a non-default port or database, set `DB_URL` to an appropriate JDBC URL. Do not commit passwords. For a different web port, use `set "RG_PORT=8081"` before either launcher and open that port.

## How to use
Browse roadmaps without logging in; select any role to view the detailed map, with grouped micro-topics on both sides of the main path. Click any node for learning guidance and a resource link. Use the search field to highlight matching nodes, Compact view to show only main/related skills, and + / − to zoom. Sign in to save progress separately for every micro-topic. Core completion still counts only main topics, and the match algorithm still uses skill levels. Data Analyst includes new foundations, collection, cleaning, exploratory analysis and reporting skills; its matching score can change compared with V2. Sign up to save topic status (not started, learning, complete, skipped), set a target and add skill proficiency. The My Skills page updates matching results. My Learning displays the target and next main topic. The Projects tab explains typical industry work and offers three project ideas per difficulty with build descriptions and technology suggestions. The Test Center replaces the old static interview prompts with personalized AI-generated written practice (see V7 below).

The score is calculated in Java using capped proficiency ratios and weights: `100 * sum(min(student/required,1) * weight) / sum(weight)`. Core topics use target 3, weight 3; related branches use target 2, weight 1. This simple rule-based heuristic is not a hiring probability. Core completion is separate: completed main nodes / total main nodes. Roadmap and project data are manually curated; Gemini is used only for the Test Center. No live job-market feed. Learning links require internet and may change.

## Source structure (paths relative to the src folder)
- `backend/src/RoleGuide.java`: Java HTTP server, REST-style APIs, session authentication, PBKDF2 password hashing, local store and JDBC store, recommendation engine.
- `frontend/index.html`, `frontend/css/style.css`, `frontend/js/app.js`: responsive frontend.
- `frontend/data/catalog.json`: original role curricula, resource links, projects and interview questions.
- `backend/data/requirements.tsv`: server-side scoring requirements.
- `backend/catalog-tools/build_catalog.py`: optional authoring script regenerates the base catalog. Then run `python backend/catalog-tools/expand_catalog.py` to restore the micro-topic groups and validation list, followed by `python backend/catalog-tools/add_notes.py` to attach explanations and `python backend/catalog-tools/add_lessons.py` for nested lessons (Python is not required to run the app).
- `backend/catalog-tools/microtopics.txt`, `backend/catalog-tools/expand_catalog.py`, `backend/data/microprogress.tsv`: original grouped curriculum and micro-topic validation.
- `run.cmd`, `src\backend\scripts\run-mysql.cmd`: Windows launchers.

## Troubleshooting
- `javac` not recognized: add your JDK bin directory to PATH.
- Address already in use: stop the other server or set `RG_PORT=8081`.
- MySQL connection refused: start your MySQL service, check its port.
- Access denied: verify the username and password and database permissions.
- Driver download failed: use `run.cmd` for local mode, or provide the JDBC driver manually.
- For API health, open `http://localhost:8080/api/health`.

## Design inspiration and limitations
The role directory and connected roadmap nodes are inspired by https://roadmap.sh/; this is an independent implementation and does not copy their source code, diagrams or branding. Branches are suggestions, not strict prerequisite constraints. This version replaces Spring Boot with the JDK's HTTP server for a dependency-free run; it is still a Java full-stack application with optional MySQL JDBC. The standard browser UI requires JavaScript. Every main topic has a curated introduction. 1,720 micro-topic entries have direct explanations; the remaining 2,612 have clearly labeled contextual study notes and parent documentation links, not individually written definitions. Browser rendering was blocked by the test environment; Java compilation, JS syntax and local progress APIs were verified. Existing V2 MySQL accounts use the same tables. To preserve V3 (or V2) local accounts, stop both apps and copy the old `src/local-data` folder into the new project folder. MySQL and Windows launchers need verification on the target PC.

## V4 changes
- Improved landing page, navigation, role cards, roadmap nodes and responsive CSS.
- Topic detail drawer with overview, learning groups, progress counts, resource links and micro-topic practice checkpoints.
- `backend/catalog-tools/topic_notes.txt`, `backend/catalog-tools/micro_notes.txt`, `backend/catalog-tools/add_notes.py` contain the editable explanations and authoring script. Existing topic IDs, role IDs and database tables are unchanged.
- To migrate from V3 local mode, stop the old server and copy its entire `src/local-data` directory to RoleGuide_V4 before starting. MySQL mode uses the same database and tables.
- V4 compilation, JavaScript syntax, catalog integrity and local registration, recommendation and progress API checks passed. Browser navigation was blocked by environment policy; visual appearance and MySQL need verification on your PC.

## V5 — deeper lesson tracking
- All 24 roadmaps retain V4 IDs. 99 selected parent concepts now have 565 distinct curated child lessons, reused across roles (2,818 entries). There are 6,657 leaf learning entries, including existing unexpanded micro-topics. The remaining original micro-topics are retained, not all expanded.
- Example: Java Backend → Java → Arrays → 12 individual lessons including 1D, 2D, multidimensional and jagged arrays. The DSA → Arrays branch focuses on array algorithms and contains 16 individual lessons.
- Open a parent to view numbered children, explanations, and an independent status dropdown next to each lesson. Sign in first to save status. Click a child for its detail panel and use Back to return to the parent. Search for a child name on the map to highlight its parent.
- Detailed lesson progress counts completed leaf entries / all leaf entries (skipped entries do not count as complete). Parent and main topic statuses remain manual and separate; old completed parent statuses do not automatically mark new children complete. Skill matching is unchanged.
- Migration: stop V4 and copy its entire local-data folder into RoleGuide_V5 before running. MySQL uses unchanged V4 tables and stable IDs. No test accounts are included.
- Java 17 target compilation, JavaScript syntax, Java API login/progress tests (all four statuses), catalog validation, and JavaScript render-function tests passed. Full browser navigation is blocked by environment policy, so end-to-end browser rendering and MySQL require verification on your PC.

## V6 — role overview and industry projects
- Each of the 24 role pages has a role-specific overview and four typical responsibilities, above the roadmap and progress controls.
- Projects opens an industry-work explanation with a concrete example, then Beginner, Intermediate and Advanced checkboxes. Beginner is selected by default; select multiple levels for more ideas or deselect all to clear the results. The filters are page state, not learning progress.
- 216 curated project ideas: nine per role, three per difficulty, each with a build description and suggested technologies. These are student practice ideas inspired by realistic work, not projects from named companies or completed solutions. Use sample/synthetic data and sandbox environments.
- `backend/catalog-tools/role_careers.txt` contains editable role and project information. Run `python backend/catalog-tools/add_careers.py` after the earlier catalog-generation scripts to apply the V6 content. Python is not needed to run the app.
- Existing V5 roadmap IDs, skill requirements, lessons, progress validation, accounts and database tables are unchanged. Stop V5 and copy its entire `src/local-data` folder into RoleGuide_V6 to preserve local accounts. MySQL mode uses the same tables.
- V6 checks: Java 17 target compilation, JavaScript syntax, all 24 role render functions, every difficulty filter and checkbox change handler, Java local server, registration, recommendations and saved progress passed. V5 catalog fields and progress IDs were verified unchanged. A full browser visual check and live MySQL test were not performed for V6.

## V7 — AI interview test center

The Interview tab is now **Test Center** for all 24 roles. Sign in, mark at least one specific roadmap entry as Completed, select Beginner, Intermediate or Advanced, and review completed and pending topic lists. The difficulty changes the question depth, not which topics are eligible. A parent and its children retain independent progress; a completed parent does not automatically complete its children.

### Activate Gemini from CMD
Get your own API key at https://aistudio.google.com/apikey. Open CMD in the extracted RoleGuide folder and run:
```cmd
run-ai.cmd
```
Paste your key when prompted (visible in the terminal). Or set it yourself for this window:
```cmd
set /p "GEMINI_API_KEY=Paste Gemini API key: "
set "GEMINI_MODEL=gemini-3.5-flash-lite"
run.cmd
```
For MySQL use `src\backend\scripts\run-mysql.cmd` instead after setting the key. The default model is configurable: if it is not enabled for your key, change `GEMINI_MODEL` to one available in your Gemini account. An internet connection and available provider quota are required. API pricing/limits depend on your Google account. Do not share keys or commit them to source control. `run.cmd` continues to work without AI; no simulated questions or scores are shown.

### How the test works
- The backend selects up to five distinct explicitly completed topics, prioritizing granular lessons. If fewer than five are complete, the test is shorter. Topics marked Not started, Learning or Skipped are excluded. The server checks saved progress again when each answer is submitted.
- Gemini generates questions, a reference answer and a 10-mark rubric. Only the current question is shown before answering.
- Write a response in the answer box, optionally including code. Submit for AI analysis, see feedback, improvement advice and a model answer. Skip earns zero. Next question advances the test. Final score is sum of earned marks divided by maximum marks. AI scoring is approximate and may be wrong; it is not an official hiring assessment.
- Resume the current attempt from the same role until the server restarts. Starting a new attempt replaces the previous one. Test attempts/results are held in server memory, not permanently stored; roadmap progress, accounts and skills are still persistent.
- The server sends selected curriculum topic names/notes and written answers to Google's Gemini API. It does not send account email, password, or the full progress profile. Avoid confidential or identifying details in answers. No API key is sent to the frontend.
- Source: `backend/src/Interview.java` implements the provider client, topic filtering, question generation and scoring endpoints. `frontend/js/app.js` and `frontend/css/style.css` contain the test-center interface.
- Existing V6 curriculum, projects, account database tables and IDs are unchanged. Stop V6 and copy its entire `src/local-data` directory into V7 to preserve local data, or continue using MySQL mode.
- Testing: local Java build, JS syntax, authentication and readiness APIs, explicit completion filtering, missing-key errors, and a mocked AI question/answer flow. Actual Gemini requests require your key and were not verified here; MySQL and full browser visual testing remain unverified.
