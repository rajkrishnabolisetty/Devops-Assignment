# ACEest Fitness & Gym Management System

A Flask web application for fitness and gym management with Docker containerization and CI/CD pipeline.

## Quick Start

### Prerequisites
- Python 3.9+
- Docker

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd aceest-fitness
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Access at: `http://localhost:5000`

## Docker Usage

### Single Container
```bash
docker build -t aceest-fitness .
docker run -p 5000:5000 aceest-fitness
```

### Docker Compose
```bash
docker-compose up -d
```

## Testing

```bash
pytest test_app.py -v
```

## Project Structure

```
├── .github/workflows/ci-cd.yml    # CI/CD pipeline
├── templates/                     # HTML templates
├── app.py                        # Main application
├── test_app.py                   # Test suite
├── requirements.txt              # Dependencies
├── Dockerfile                    # Container config
├── docker-compose.yml            # Multi-service setup
└── README.md                     # Documentation
```

## API Endpoints

- `GET /` - Home page
- `GET /api/workouts` - Get all workouts
- `POST /api/workouts` - Add workout
- `DELETE /api/workouts/<id>` - Delete workout
- `GET /health` - Health check



