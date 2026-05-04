import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Box,
  Card,
  CardContent,
  TextField,
  Button,
  Typography,
  MenuItem,
  Alert,
  CircularProgress,
} from '@mui/material';
import { createSession, getTopics } from '../services/api';

const FacultyPanel = () => {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [topics, setTopics] = useState([]);
  const [formData, setFormData] = useState({
    student_id: '',
    student_name: '',
    topic: '',
    difficulty_level: 'medium',
    max_questions: 5,
  });

  useEffect(() => {
    loadTopics();
  }, []);

  const loadTopics = async () => {
    try {
      const data = await getTopics();
      setTopics(data.topics || []);
    } catch (err) {
      console.error('Failed to load topics:', err);
      setTopics([
        'Database Management Systems',
        'Operating Systems',
        'Data Structures and Algorithms',
      ]);
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      const response = await createSession(formData);
      // Navigate to student panel with session ID
      navigate(`/student/${response.session_id}`);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to create session');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box sx={{ maxWidth: 600, mx: 'auto', mt: 4 }}>
      <Card>
        <CardContent>
          <Typography variant="h5" component="h2" gutterBottom>
            👨‍🏫 Faculty Panel - Create Viva Session
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>
            Set up a new viva examination session for a student
          </Typography>

          {error && (
            <Alert severity="error" sx={{ mb: 2 }}>
              {error}
            </Alert>
          )}

          <form onSubmit={handleSubmit}>
            <TextField
              fullWidth
              label="Student ID"
              name="student_id"
              value={formData.student_id}
              onChange={handleChange}
              required
              margin="normal"
              placeholder="e.g., S12345"
            />

            <TextField
              fullWidth
              label="Student Name"
              name="student_name"
              value={formData.student_name}
              onChange={handleChange}
              required
              margin="normal"
              placeholder="e.g., John Doe"
            />

            <TextField
              fullWidth
              select
              label="Topic"
              name="topic"
              value={formData.topic}
              onChange={handleChange}
              required
              margin="normal"
            >
              {topics.map((topic) => (
                <MenuItem key={topic} value={topic}>
                  {topic}
                </MenuItem>
              ))}
            </TextField>

            <TextField
              fullWidth
              select
              label="Difficulty Level"
              name="difficulty_level"
              value={formData.difficulty_level}
              onChange={handleChange}
              required
              margin="normal"
            >
              <MenuItem value="easy">Easy</MenuItem>
              <MenuItem value="medium">Medium</MenuItem>
              <MenuItem value="hard">Hard</MenuItem>
            </TextField>

            <TextField
              fullWidth
              type="number"
              label="Number of Questions"
              name="max_questions"
              value={formData.max_questions}
              onChange={handleChange}
              required
              margin="normal"
              inputProps={{ min: 3, max: 5 }}
              helperText="Between 3 and 5 questions"
            />

            <Button
              type="submit"
              variant="contained"
              fullWidth
              size="large"
              disabled={loading}
              sx={{ mt: 3 }}
            >
              {loading ? (
                <CircularProgress size={24} color="inherit" />
              ) : (
                'Start Viva Session'
              )}
            </Button>
          </form>
        </CardContent>
      </Card>
    </Box>
  );
};

export default FacultyPanel;

// Made with Bob
