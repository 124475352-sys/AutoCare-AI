# AutoCare AI

## Project Overview

AutoCare AI is a vehicle maintenance assistant.

The application allows users to select a supported vehicle and maintenance task. It uses Google Gemini to generate a beginner-friendly maintenance overview, while technical specifications are retrieved separately from a SQLite database.

The aim is to make maintenance information easier to understand without relying on AI to invent technical specifications.

## Features

- Vehicle selection through dependent dropdown menus.
- Vehicle and maintenance task validation.
- AI-generated maintenance guidance using Google Gemini.
- Separate display of verified technical specifications and their sources.
- Warnings when verified specifications are unavailable.
- AI output validation.
- Safe fallback messages if the AI service fails or returns unsuitable output.
- Five supported vehicle configurations.
- Automated unit and integration testing.

## Technologies Used

- Python 3.14
- Flask
- SQLite
- Google Gemini API
- python-dotenv
- HTML, CSS and JavaScript
- pytest
- pytest-cov
- Git and GitHub

## Project Architecture

The application follows a layered modular monolith architecture. Each module has a separate responsibility while running as part of a single application.

| Component | Responsibility |
|---|---|
| app.py | Flask routes and application controller |
| ai_guide.py | AI integration, output validation and failure handling |
| database.py | SQLite database setup and data access |
| vehicle_validation.py | Vehicle validation |
| maintenance_data.py | Maintenance tasks and verified specifications |
| seed_specifications.py | Initial technical specification data |
| templates/ | HTML pages |
| static/ | CSS and JavaScript |
| tests/ | Automated testing |
| sources.md | Technical specification references |

The original AIGuide interface from Deliverable 2 has been retained.

GeminiAIGuide provides live AI-generated responses, MockAIGuide remains available for testing, and SafeAIGuide handles AI failures and output validation.

This allows the AI provider to be replaced without restructuring the application.

## Installation

The following instructions use Windows PowerShell. Python and Git must be installed.

Clone the repository:

```powershell
git clone https://github.com/124475352-sys/AutoCare-AI.git
cd AutoCare-AI
```

Create a virtual environment:

```powershell
py -m venv .venv
```

Install the required dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Gemini API Configuration

The application uses a Google Gemini API key to generate live AI responses.

1. Visit https://aistudio.google.com/apikey
2. Create an API key.
3. Create a file named `.env` in the main project folder.
4. Add the following:

```text
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace the placeholder with your own API key.

The selected model must be available to your Google AI Studio project. API access is subject to usage limits and service availability.

The `.env` file is excluded from Git using `.gitignore`. API keys should never be committed to the repository.

If the API key is missing or the AI service is unavailable, the application displays a safe fallback message.

## Database Setup

Run the following command to initialise the database and populate the supported vehicles and maintenance tasks:

```powershell
.\.venv\Scripts\python.exe database.py
```

Populate the technical specifications:

```powershell
.\.venv\Scripts\python.exe seed_specifications.py
```

## Running the Application

Start the Flask application:

```powershell
.\.venv\Scripts\python.exe app.py
```

Open the following address in a web browser:

http://127.0.0.1:5000

Select a supported vehicle, choose a maintenance task and generate a maintenance guide.

## Supported Vehicles

| Make | Model | Year | Engine |
|---|---|---|---|
| Opel | Astra | 2015 | 1.3 CDTI (A13DTE) |
| Audi | A3 | 2016 | 1.6 TDI 110 |
| Volkswagen | Golf | 2016 | 1.6 TDI 110 |
| Ford | Focus | 2015 | 1.6 TDCi |
| Ford | Fiesta | 2017 | 1.25 Petrol |

## Supported Maintenance Tasks

- Engine Oil Change
- Air Filter Replacement

Both maintenance tasks are available for all five vehicle configurations.

The additional vehicles support general AI-generated maintenance guidance. Where verified technical specifications are unavailable, the application displays a warning rather than inventing values.

The supported engine labels are prototype catalogue entries and do not guarantee compatibility with every vehicle variant.

## AI Safety and Risk Mitigation

Technical specifications are retrieved separately from the database rather than relying on AI-generated values.

Gemini is instructed to provide general maintenance guidance without inventing technical specifications such as oil capacities or torque settings.

The SafeAIGuide component checks generated responses for digits and certain written-out numerical specifications.

If a response fails validation, the application displays a safe fallback message.

The application handles:

- AI connection failures.
- API errors.
- Request timeouts.
- Empty AI responses.
- Potentially unverified numerical values.
- Unsupported vehicles and maintenance tasks.
- Missing technical specifications.

Users are advised to consult the official vehicle service manual or a qualified mechanic.

The current validation mechanism reduces risk but cannot guarantee that every AI response is accurate or safe. It may also reject otherwise acceptable guidance.

No personal information, vehicle registration numbers or user accounts are required.

## Testing

Automated tests can be run using:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

To measure code coverage:

```powershell
.\.venv\Scripts\python.exe -m pytest --cov=app --cov=database --cov=vehicle_validation --cov=maintenance_data --cov=ai_guide --cov-report=term-missing
```

### Final Test Results

- 60 automated tests passed.
- Testing completed in 3.86 seconds.
- Overall core application statement coverage: 88%.

| Module | Statements | Missing | Coverage |
|---|---:|---:|---:|
| ai_guide.py | 54 | 17 | 69% |
| app.py | 58 | 1 | 98% |
| database.py | 97 | 2 | 98% |
| maintenance_data.py | 18 | 5 | 72% |
| vehicle_validation.py | 16 | 3 | 81% |
| Total | 243 | 28 | 88% |

The automated tests cover:

- Vehicle validation.
- Database operations.
- Maintenance data retrieval.
- Flask application integration.
- Successful AI responses.
- AI connection failures.
- AI timeouts.
- Empty AI responses.
- Rejection of potentially unverified technical values.
- Validation of the five supported vehicle configurations.
- Prevention of duplicate vehicle records.

Simulated AI providers are used during automated testing to avoid unnecessary API requests.

Live Gemini responses were also tested separately during development.

Code coverage measures executed Python statements and does not measure AI response accuracy or frontend code.

## Deliverable 3 Improvements

The main improvements made since Deliverable 2 include:

- Integration of the real Google Gemini API.
- Retention of the original AI component interface.
- Implementation of AI failure handling.
- Implementation of AI output validation.
- Integration of live AI with the Flask application.
- Expansion from one to five vehicle configurations.
- Increase from 48 to 60 passing automated tests.
- Increase in core application coverage from approximately 87% to 88%.
- Updated project documentation.

## Current Limitations

- Only five vehicle configurations and two maintenance tasks are supported.
- Verified technical specifications remain limited, particularly for the newly added vehicles.
- The application depends on internet access and Gemini API availability.
- AI responses may vary between requests.
- Output validation cannot identify every inaccurate or unsafe statement.
- A database verification flag alone does not guarantee source accuracy.
- SQLite and the local Flask development server are intended for prototype use.

## Future Improvements

- Expand the range of supported vehicles.
- Add more maintenance tasks.
- Add more verified technical specifications.
- Improve AI output validation.
- Improve the user interface.
- Conduct further usability testing.
- Review maintenance guidance with qualified automotive professionals.
- Introduce cloud-based infrastructure if required for scalability.

## Version Control

Git and GitHub were used to manage the project.

Regular commits were made throughout Deliverable 3 to record changes to AI integration, failure handling, safety validation, automated testing, vehicle expansion and documentation.

Repository:

https://github.com/124475352-sys/AutoCare-AI

## Disclaimer

AutoCare AI is an academic prototype. It is not a replacement for official manufacturer documentation or professional mechanical advice.

