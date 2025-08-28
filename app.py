from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import json
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Data storage file
DATA_FILE = 'workouts.json'

class WorkoutManager:
    def __init__(self):
        self.workouts = self.load_workouts()
    
    def load_workouts(self):
        """Load workouts from JSON file"""
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return []
        return []
    
    def save_workouts(self):
        """Save workouts to JSON file"""
        with open(DATA_FILE, 'w') as f:
            json.dump(self.workouts, f, indent=2)
    
    def add_workout(self, workout_name, duration):
        """Add a new workout"""
        if not workout_name or not duration:
            return False, "Please enter both workout name and duration."
        
        try:
            duration = int(duration)
            if duration <= 0:
                return False, "Duration must be a positive number."
            
            workout = {
                'id': len(self.workouts) + 1,
                'workout': workout_name.strip(),
                'duration': duration
            }
            self.workouts.append(workout)
            self.save_workouts()
            return True, f"'{workout_name}' added successfully!"
        except ValueError:
            return False, "Duration must be a valid number."
    
    def get_workouts(self):
        """Get all workouts"""
        return self.workouts
    
    def delete_workout(self, workout_id):
        """Delete a workout by ID"""
        self.workouts = [w for w in self.workouts if w['id'] != workout_id]
        self.save_workouts()
        return True
    
    def get_total_duration(self):
        """Calculate total workout duration"""
        return sum(workout['duration'] for workout in self.workouts)

# Initialize workout manager
workout_manager = WorkoutManager()

@app.route('/')
def index():
    """Home page displaying all workouts"""
    workouts = workout_manager.get_workouts()
    total_duration = workout_manager.get_total_duration()
    return render_template('index.html', workouts=workouts, total_duration=total_duration)

@app.route('/add_workout', methods=['GET', 'POST'])
def add_workout():
    """Add workout page"""
    if request.method == 'POST':
        workout_name = request.form.get('workout')
        duration = request.form.get('duration')
        
        success, message = workout_manager.add_workout(workout_name, duration)
        
        if success:
            flash(message, 'success')
            return redirect(url_for('index'))
        else:
            flash(message, 'error')
    
    return render_template('add_workout.html')

@app.route('/delete_workout/<int:workout_id>', methods=['POST'])
def delete_workout(workout_id):
    """Delete a workout"""
    workout_manager.delete_workout(workout_id)
    flash('Workout deleted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/api/workouts', methods=['GET'])
def api_get_workouts():
    """API endpoint to get all workouts"""
    workouts = workout_manager.get_workouts()
    return jsonify({
        'workouts': workouts,
        'total_duration': workout_manager.get_total_duration(),
        'count': len(workouts)
    })

@app.route('/api/workouts', methods=['POST'])
def api_add_workout():
    """API endpoint to add a workout"""
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    workout_name = data.get('workout')
    duration = data.get('duration')
    
    success, message = workout_manager.add_workout(workout_name, duration)
    
    if success:
        return jsonify({'message': message, 'success': True}), 201
    else:
        return jsonify({'error': message, 'success': False}), 400

@app.route('/health')
def health_check():
    """Health check endpoint for monitoring"""
    return jsonify({
        'status': 'healthy',
        'service': 'ACEest Fitness Tracker',
        'version': '1.0.0'
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)