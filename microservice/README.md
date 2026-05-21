# Attendance Microservice

This microservice is a standalone Flask API that works with the copied OEL2 EMS database.

## Location
`OEL3/OEL2/microservice`

## Endpoints
- `GET /health` — service health check
- `GET /api/employees` — list all employees
- `GET /api/employees/<employee_id>/attendance` — get attendance records for an employee
- `POST /api/attendance/mark` — save a new attendance record

## Run locally
1. Create a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the service:
   ```bash
   python app.py
   ```

## Docker
Build and run the container:

```bash
docker build -t attendance-microservice .
docker run -p 5001:5001 attendance-microservice
```

## Database
By default the service uses the copied OEL2 Flask database file at:
`OEL3/OEL2/WEB_END/app/ems_database.db`

You can override the database with `DATABASE_URL`.
