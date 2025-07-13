# NeuroNest AI Healthcare API - Architecture Blueprint

## Project Overview
**Name**: NeuroNest AI Healthcare API  
**Version**: 2.0.0  
**Framework**: FastAPI  
**Purpose**: Healthcare chatbot backend with AI agents and WhatsApp integration

## Architecture Components

### 1. Core Components
- **FastAPI Application** (`api/main.py`) - Main API server
- **AI Agents** - Specialized healthcare agents using OpenAI agents library
- **WhatsApp Integration** - Twilio-based messaging system
- **Scheduler** - Medicine reminder scheduling system

### 2. AI Agents Registry
| Agent Name | Purpose | Keywords |
|------------|---------|----------|
| Welcome Agent | First contact & service routing | welcome, hello |
| Health Check Agent | Common symptoms & OTC medicines | health, symptoms |
| COVID-19 Agent | Pandemic information & guidelines | covid, virus |
| Emergency Agent | Life-threatening situations | emergency, urgent |
| Medicine Reminder Agent | Medication scheduling | medicine, reminder |
| Diet Agent | Nutrition advice | diet, nutrition |
| Mental Health Agent | Emotional support | mental, anxiety |
| Registration Agent | Patient registration & routing | register, signup |

### 3. API Endpoints Registry
| Method | Endpoint | Purpose | Input Model |
|--------|----------|---------|-------------|
| POST | `/api/register` | Patient registration | PatientRegistration |
| POST | `/api/query` | Agent communication | AgentQuery |
| POST | `/api/emergency` | Emergency alerts | EmergencyAlert |
| POST | `/api/medicine-reminder` | Schedule reminders | ReminderRequest |
| GET | `/api/services` | List available services | None |

### 4. Data Models
- **PatientRegistration**: name, phone, age, service
- **AgentQuery**: agent_name, message
- **EmergencyAlert**: patient_name, condition
- **ReminderRequest**: phone, medicine_name, reminder_time

### 5. External Dependencies
- **OpenAI Agents** - Agent framework
- **Twilio** - WhatsApp messaging
- **Gemini API** - AI model provider
- **Schedule** - Task scheduling
- **FastAPI** - Web framework

### 6. Configuration Requirements
- **GEMINI_API_KEY** - AI model access
- **TWILIO_ACCOUNT_SID** - Twilio account ID
- **TWILIO_AUTH_TOKEN** - Twilio authentication
- **TWILIO_WHATSAPP_NUMBER** - WhatsApp sender number

### 7. Deployment Setup
- **Vercel Configuration** - `vercel.json` for cloud deployment
- **Python Requirements** - `requirements.txt` and `pyproject.toml`
- **Environment Variables** - `.env` file for sensitive data

## File Structure
```
hackfest-3.0-backend/
├── api/
│   └── main.py              # Main FastAPI application
├── pyproject.toml           # Project configuration
├── requirements.txt         # Python dependencies
├── vercel.json             # Vercel deployment config
├── README.md               # Project documentation
└── .env                    # Environment variables (to be created)
```

## Security Considerations
- Environment variables for sensitive data
- CORS enabled for all origins (development only)
- Input validation using Pydantic models
- Agent-specific instruction boundaries

## Scheduled Tasks
- Daily medicine reminders via WhatsApp
- Background scheduler thread for reminder execution

## Integration Points
- **Frontend**: REST API endpoints for UI integration
- **WhatsApp**: Twilio API for messaging
- **AI**: Gemini API for agent intelligence
- **Browser**: WhatsApp Web for emergency alerts

---
*Last Updated: [Current Date]*
*Version: 1.0.0* 