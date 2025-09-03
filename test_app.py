import pytest
import json
import os
import tempfile
from app import app, WorkoutManager

@pytest.fixture
def client():
    """Create a test client for the Flask application"""
    # Create a temporary file for testing
    db_fd, app.config['DATABASE'] = tempfile.mkstemp()
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    
    # Reset the WorkoutManager instance before each test
    from app import workout_manager
    workout_manager.workouts = []
    
    with app.test_client() as client:
        with app.app_context():
            yield client
    
    os.close(db_fd)
    os.unlink(app.config['DATABASE'])

@pytest.fixture
def workout_manager():
    """Create a WorkoutManager instance for testing"""
    # Use a temporary file for testing
    temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
    temp_file.close()
    
    class TestWorkoutManager(WorkoutManager):
        def __init__(self):
            self.data_file = temp_file.name
            self.workouts = []  # Always start with empty workouts
        
        def load_workouts(self):
            if os.path.exists(self.data_file):
                try:
                    with open(self.data_file, 'r') as f:
                        return json.load(f)
                except (json.JSONDecodeError, FileNotFoundError):
                    return []
            return []
        
        def save_workouts(self):
            with open(self.data_file, 'w') as f:
                json.dump(self.workouts, f, indent=2)
    
    manager = TestWorkoutManager()
    yield manager
    
    # Cleanup
    if os.path.exists(temp_file.name):
        os.unlink(temp_file.name)

class TestWorkoutManager:
    """Test cases for WorkoutManager class"""
    
    def test_add_workout_success(self, workout_manager):
        """Test successful workout addition"""
        success, message = workout_manager.add_workout("Running", "30")
        assert success is True
        assert "Running" in message
        assert len(workout_manager.get_workouts()) == 1
    
    def test_add_workout_empty_name(self, workout_manager):
        """Test workout addition with empty name"""
        success, message = workout_manager.add_workout("", "30")
        assert success is False
        assert "Please enter both" in message
    
    def test_add_workout_empty_duration(self, workout_manager):
        """Test workout addition with empty duration"""
        success, message = workout_manager.add_workout("Running", "")
        assert success is False
        assert "Please enter both" in message
    
    def test_add_workout_invalid_duration(self, workout_manager):
        """Test workout addition with invalid duration"""
        success, message = workout_manager.add_workout("Running", "abc")
        assert success is False
        assert "must be a valid number" in message
    
    def test_add_workout_negative_duration(self, workout_manager):
        """Test workout addition with negative duration"""
        success, message = workout_manager.add_workout("Running", "-10")
        assert success is False
        assert "must be a positive number" in message
    
    def test_add_workout_zero_duration(self, workout_manager):
        """Test workout addition with zero duration"""
        success, message = workout_manager.add_workout("Running", "0")
        assert success is False
        assert "must be a positive number" in message
    
    def test_get_workouts_empty(self, workout_manager):
        """Test getting workouts when none exist"""
        workouts = workout_manager.get_workouts()
        assert workouts == []
    
    def test_get_workouts_with_data(self, workout_manager):
        """Test getting workouts when data exists"""
        workout_manager.add_workout("Running", "30")
        workout_manager.add_workout("Swimming", "45")
        
        workouts = workout_manager.get_workouts()
        assert len(workouts) == 2
        assert workouts[0]['workout'] == "Running"
        assert workouts[0]['duration'] == 30
        assert workouts[1]['workout'] == "Swimming"
        assert workouts[1]['duration'] == 45
    
    def test_delete_workout(self, workout_manager):
        """Test workout deletion"""
        workout_manager.add_workout("Running", "30")
        workout_manager.add_workout("Swimming", "45")
        
        initial_count = len(workout_manager.get_workouts())
        workout_manager.delete_workout(1)
        
        assert len(workout_manager.get_workouts()) == initial_count - 1
    
    def test_get_total_duration_empty(self, workout_manager):
        """Test total duration calculation with no workouts"""
        total = workout_manager.get_total_duration()
        assert total == 0
    
    def test_get_total_duration_with_workouts(self, workout_manager):
        """Test total duration calculation with workouts"""
        workout_manager.add_workout("Running", "30")
        workout_manager.add_workout("Swimming", "45")
        
        total = workout_manager.get_total_duration()
        assert total == 75

class TestFlaskRoutes:
    """Test cases for Flask routes"""
    
    def test_index_route(self, client):
        """Test the index route"""
        response = client.get('/')
        assert response.status_code == 200
        assert b'ACEest Fitness' in response.data
    
    def test_add_workout_get(self, client):
        """Test GET request to add workout page"""
        response = client.get('/add_workout')
        assert response.status_code == 200
        assert b'Add New Workout' in response.data
    
    def test_add_workout_post_success(self, client):
        """Test successful POST request to add workout"""
        response = client.post('/add_workout', data={
            'workout': 'Running',
            'duration': '30'
        }, follow_redirects=True)
        assert response.status_code == 200
        assert b'Running' in response.data
    
    def test_add_workout_post_empty_data(self, client):
        """Test POST request with empty data"""
        response = client.post('/add_workout', data={
            'workout': '',
            'duration': ''
        })
        assert response.status_code == 200
        # Should stay on the same page with error
    
    def test_add_workout_post_invalid_duration(self, client):
        """Test POST request with invalid duration"""
        response = client.post('/add_workout', data={
            'workout': 'Running',
            'duration': 'abc'
        })
        assert response.status_code == 200
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get('/health')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert data['service'] == 'ACEest Fitness Tracker'
        assert 'version' in data
    
    def test_api_get_workouts_empty(self, client):
        """Test API endpoint for getting workouts when empty"""
        response = client.get('/api/workouts')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['workouts'] == []
        assert data['total_duration'] == 0
        assert data['count'] == 0
    
    def test_api_add_workout_success(self, client):
        """Test API endpoint for adding workout successfully"""
        response = client.post('/api/workouts', 
                             json={'workout': 'Running', 'duration': 30},
                             content_type='application/json')
        assert response.status_code == 201
        
        data = json.loads(response.data)
        assert data['success'] is True
        assert 'Running' in data['message']
    
    def test_api_add_workout_no_data(self, client):
        """Test API endpoint with no JSON data"""
        response = client.post('/api/workouts')
        assert response.status_code == 415  # Unsupported Media Type when no Content-Type header
        
        # Flask returns HTML error page for 415, not JSON
        assert b'Unsupported Media Type' in response.data
    
    def test_api_add_workout_invalid_data(self, client):
        """Test API endpoint with invalid data"""
        response = client.post('/api/workouts', 
                             json={'workout': '', 'duration': 'abc'},
                             content_type='application/json')
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert data['success'] is False
        assert 'error' in data

class TestIntegration:
    """Integration tests"""
    
    def test_full_workout_flow(self, client):
        """Test complete workflow of adding and viewing workouts"""
        # Add a workout via web form
        response = client.post('/add_workout', data={
            'workout': 'Running',
            'duration': '30'
        }, follow_redirects=True)
        assert response.status_code == 200
        
        # Check if workout appears on index page
        response = client.get('/')
        assert b'Running' in response.data
        assert b'30' in response.data
        
        # Add another workout via API
        response = client.post('/api/workouts', 
                             json={'workout': 'Swimming', 'duration': 45},
                             content_type='application/json')
        assert response.status_code == 201
        
        # Check API response
        response = client.get('/api/workouts')
        data = json.loads(response.data)
        assert data['count'] == 2
        assert data['total_duration'] == 75
    
    def test_workout_persistence(self, client):
        """Test that workouts persist between requests"""
        # Add workout
        client.post('/add_workout', data={
            'workout': 'Cycling',
            'duration': '60'
        })
        
        # Make multiple requests to ensure data persists
        for _ in range(3):
            response = client.get('/api/workouts')
            data = json.loads(response.data)
            assert data['count'] == 1
            assert data['workouts'][0]['workout'] == 'Cycling'
            assert data['workouts'][0]['duration'] == 60

if __name__ == '__main__':
    pytest.main(['-v', __file__])