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

## GitHub Actions Pipeline

A brief overview of the GitHub Actions pipeline:

### Pipeline Structure
The CI/CD pipeline consists of 3 main jobs:

1. **Test** - Runs unit tests with pytest
2. **Docker Build** - Builds and tests Docker image
3. **Deploy** - Simulates deployment (runs only on main branch)

### Workflow Triggers
- Push to main/master branch
- Pull requests to main/master branch

### Key Features
- Python 3.11 environment
- Automated testing with pytest
- Docker image building and basic functionality testing
- Simple deployment simulation


