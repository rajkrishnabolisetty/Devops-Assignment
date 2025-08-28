# ACEest Fitness & Gym Management System

[![CI/CD Pipeline](https://github.com/yourusername/aceest-fitness/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/yourusername/aceest-fitness/actions/workflows/ci-cd.yml)
[![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-2.3.3-green.svg)](https://flask.palletsprojects.com/)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://www.docker.com/)

A modern, containerized Flask web application for fitness and gym management, featuring automated CI/CD pipelines, comprehensive testing, and Docker containerization.

## 🚀 Features

- **Web-based Fitness Tracker**: Add, view, and manage workout sessions
- **RESTful API**: Complete API endpoints for workout management
- **Responsive Design**: Modern UI with Bootstrap and Font Awesome
- **Comprehensive Testing**: Unit tests with pytest and coverage reporting
- **Docker Containerization**: Fully containerized application
- **CI/CD Pipeline**: Automated testing, building, and deployment with GitHub Actions
- **Health Monitoring**: Built-in health check endpoints
- **Security**: Non-root user execution and security scanning

## 📋 Table of Contents

- [Quick Start](#quick-start)
- [Local Development](#local-development)
- [Docker Usage](#docker-usage)
- [Testing](#testing)
- [API Documentation](#api-documentation)
- [CI/CD Pipeline](#cicd-pipeline)
- [Project Structure](#project-structure)
- [Contributing](#contributing)

## 🏃‍♂️ Quick Start

### Prerequisites

- Python 3.9 or higher
- Docker (optional, for containerized deployment)
- Git (for version control)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/aceest-fitness.git
   cd aceest-fitness
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Access the application**:
   Open your browser and navigate to `http://localhost:5000`

## 💻 Local Development

### Setting up the Development Environment

1. **Install development dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set environment variables** (optional):
   ```bash
   export FLASK_ENV=development
   export FLASK_DEBUG=1
   ```

3. **Run in development mode**:
   ```bash
   flask run --debug
   ```

### Development Features

- **Hot Reload**: Automatic server restart on code changes
- **Debug Mode**: Detailed error messages and interactive debugger
- **Development Server**: Built-in Flask development server

## 🐳 Docker Usage

### Building the Docker Image

```bash
# Build the image
docker build -t aceest-fitness .

# Run the container
docker run -p 5000:5000 aceest-fitness
```

### Using Docker Compose (Optional)

Create a `docker-compose.yml` file:

```yaml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
    volumes:
      - ./data:/app/data
```

Run with Docker Compose:
```bash
docker-compose up -d
```

### Docker Health Check

The container includes a health check that monitors the `/health` endpoint:

```bash
# Check container health
docker ps
# Look for "healthy" status
```

## 🧪 Testing

### Running Tests Locally

1. **Run all tests**:
   ```bash
   pytest test_app.py -v
   ```

2. **Run tests with coverage**:
   ```bash
   pytest test_app.py --cov=app --cov-report=html
   ```

3. **Run specific test categories**:
   ```bash
   # Test only WorkoutManager class
   pytest test_app.py::TestWorkoutManager -v
   
   # Test only Flask routes
   pytest test_app.py::TestFlaskRoutes -v
   
   # Test integration scenarios
   pytest test_app.py::TestIntegration -v
   ```

### Test Coverage

The test suite covers:
- ✅ WorkoutManager class functionality
- ✅ Flask route handlers
- ✅ API endpoints
- ✅ Error handling
- ✅ Integration workflows
- ✅ Data persistence

### Continuous Testing

Tests are automatically executed in the CI/CD pipeline on every push and pull request.

## 📚 API Documentation

### Base URL
```
http://localhost:5000
```

### Endpoints

#### Health Check
```http
GET /health
```
**Response:**
```json
{
  "status": "healthy",
  "service": "ACEest Fitness Tracker",
  "version": "1.0.0",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

#### Get All Workouts
```http
GET /api/workouts
```
**Response:**
```json
{
  "workouts": [
    {
      "workout": "Running",
      "duration": 30,
      "timestamp": "2024-01-15T10:00:00Z"
    }
  ],
  "count": 1,
  "total_duration": 30
}
```

#### Add New Workout
```http
POST /api/workouts
Content-Type: application/json

{
  "workout": "Swimming",
  "duration": 45
}
```
**Response:**
```json
{
  "success": true,
  "message": "Workout 'Swimming' added successfully!"
}
```

#### Delete Workout
```http
DELETE /api/workouts/<int:workout_id>
```

### Web Interface

- **Home Page**: `/` - View all workouts and statistics
- **Add Workout**: `/add_workout` - Form to add new workouts
- **Delete Workout**: `/delete_workout/<int:workout_id>` - Remove specific workout

## 🔄 CI/CD Pipeline

### Pipeline Overview

The GitHub Actions pipeline automatically:

1. **Code Quality Checks**
   - Linting with flake8
   - Code formatting validation
   - Security scanning

2. **Testing**
   - Unit tests with pytest
   - Coverage reporting
   - Integration tests

3. **Docker Operations**
   - Build Docker image
   - Security scanning with Trivy
   - Container functionality testing

4. **Deployment**
   - Automated deployment (simulation)
   - Notification system
   - Rollback capabilities

### Pipeline Triggers

- **Push to main/master branch**: Full pipeline execution
- **Pull Requests**: Testing and validation only
- **Manual trigger**: Available through GitHub Actions UI

### Pipeline Status

Monitor pipeline status through:
- GitHub Actions tab in your repository
- Status badges in this README
- Email notifications (configurable)

### Workflow File

The pipeline is defined in `.github/workflows/ci-cd.yml` and includes:

- **Test Job**: Python testing and linting
- **Docker Build Job**: Container creation and testing
- **Integration Test Job**: End-to-end testing
- **Deploy Job**: Production deployment
- **Cleanup Job**: Resource cleanup

## 📁 Project Structure

```
aceest-fitness/
├── .github/
│   └── workflows/
│       └── ci-cd.yml          # CI/CD pipeline configuration
├── templates/
│   ├── base.html              # Base template
│   ├── index.html             # Home page template
│   └── add_workout.html       # Add workout form template
├── app.py                     # Main Flask application
├── test_app.py                # Comprehensive test suite
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Docker container configuration
├── .dockerignore             # Docker ignore file
├── .gitignore                # Git ignore file
├── workouts.json             # Data storage (auto-generated)
└── README.md                 # Project documentation
```

## 🛠️ Technology Stack

- **Backend**: Flask 2.3.3
- **Frontend**: HTML5, CSS3, Bootstrap 5, Font Awesome
- **Testing**: Pytest, pytest-flask, pytest-cov
- **Containerization**: Docker
- **CI/CD**: GitHub Actions
- **Security**: Trivy scanner, non-root containers
- **Web Server**: Gunicorn (production)

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|----------|
| `FLASK_ENV` | Flask environment | `production` |
| `FLASK_DEBUG` | Debug mode | `False` |
| `PORT` | Application port | `5000` |

### Data Storage

- **Development**: JSON file (`workouts.json`)
- **Production**: Persistent volume mount recommended
- **Docker**: `/app/data` directory for persistence

## 🚀 Deployment

### Production Deployment

1. **Using Docker**:
   ```bash
   docker run -d \
     --name aceest-fitness \
     -p 80:5000 \
     -v $(pwd)/data:/app/data \
     aceest-fitness:latest
   ```

2. **Using Docker Compose**:
   ```bash
   docker-compose -f docker-compose.prod.yml up -d
   ```

3. **Cloud Deployment**:
   - AWS ECS/Fargate
   - Google Cloud Run
   - Azure Container Instances
   - Heroku Container Registry

### Monitoring

- **Health Check**: `GET /health`
- **Application Logs**: Docker logs or application logs
- **Metrics**: Custom metrics endpoint (future enhancement)

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes**
4. **Run tests**: `pytest test_app.py`
5. **Commit changes**: `git commit -m 'Add amazing feature'`
6. **Push to branch**: `git push origin feature/amazing-feature`
7. **Open a Pull Request**

### Development Guidelines

- Follow PEP 8 style guidelines
- Write comprehensive tests for new features
- Update documentation for significant changes
- Ensure all CI/CD checks pass

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Flask community for the excellent web framework
- Docker for containerization technology
- GitHub Actions for CI/CD capabilities
- Bootstrap and Font Awesome for UI components

## 📞 Support

For support and questions:

- **Issues**: [GitHub Issues](https://github.com/yourusername/aceest-fitness/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/aceest-fitness/discussions)
- **Email**: support@aceest-fitness.com

---

**Built with ❤️ for ACEest Fitness & Gym**