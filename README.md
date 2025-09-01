readme_content = """
# JobMatcher – FastAPI Project

## Project Overview

**JobMatcher** is a FastAPI-based backend API for job seekers and employers.  
It allows:

- Job seekers to browse and apply for jobs  
- Employers to post and manage job openings  
- Role-based access control (Job Seeker, Employer, Admin)  
- JWT-based authentication for secure access  
- Tracking applications, statuses, and analytics-ready endpoints  

This project simulates a real-world recruitment platform and is fully extendable.

## Features

### 1. User Management
- User registration (Job Seeker / Employer)  
- JWT-based authentication  
- Profile management  

### 2. Job Management
- Employers can create, update, and list job postings  
- Jobs include title, description, requirements, location, salary  

### 3. Job Applications
- Job seekers can apply for jobs  
- Employers can view applications for their jobs  
- Application status: applied, shortlisted, interview, hired, rejected  

### 4. Security
- Role-based access control  
- Password hashing using bcrypt  
- JWT token authentication  

### 5. API Endpoints
- **User**
  - POST /users/register → Register new user  
  - POST /users/login → Login and get JWT token  
- **Jobs**
  - POST /jobs/ → Create a job (Employer only)  
  - GET /jobs/ → List all jobs  
- **Applications**
  - POST /applications/ → Apply for a job  
  - GET /applications/ → List applications (Job Seeker / Employer)  

## Running the Project

1. Clone the repository
```bash
git clone jobmatcher-fastapi
cd jobmatcher-fastapi



#2.Install dependencies
pip install -r requirements.txt



#3.Run the server
uvicorn app.main:app --reload



