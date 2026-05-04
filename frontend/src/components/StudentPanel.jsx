import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Box,
  Card,
  CardContent,
  TextField,
  Button,
  Typography,
  Alert,
  CircularProgress,
  LinearProgress,
  Chip,
  Paper,
} from '@mui/material';
import { submitAnswer, getSession } from '../services/api';

const StudentPanel = () => {
  const { sessionId } = useParams();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [session, setSession] = useState(null);
  const [currentQuestion, setCurrentQuestion] = useState(null);
  const [answer, setAnswer] = useState('');
  const [evaluation, setEvaluation] = useState(null);
  const [showEvaluation, setShowEvaluation] = useState(false);

  useEffect(() => {
    if (sessionId) {
      loadSession();
    }
  }, [sessionId]);

  const loadSession = async () => {
    try {
      const data = await getSession(sessionId);
      setSession(data);
      // Get the last unanswered question
      const answeredCount = data.answers?.length || 0;
      if (data.questions && data.questions[answeredCount]) {
        setCurrentQuestion(data.questions[answeredCount]);
      }
    } catch (err) {
      setError('Failed to load session');
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!answer.trim()) {
      setError('Please provide an answer');
      return;
    }

    setError('');
    setLoading(true);

    try {
      const response = await submitAnswer(sessionId, {
        question_id: currentQuestion.question_id,
        answer_text: answer,
      });

      setEvaluation(response.evaluation);
      setShowEvaluation(true);

      // Check if session is complete
      if (response.session_complete) {
        setTimeout(() => {
          navigate(`/results/${sessionId}`);
        }, 3000);
      } else if (response.next_question) {
        // Prepare for next question
        setTimeout(() => {
          setCurrentQuestion(response.next_question);
          setAnswer('');
          setShowEvaluation(false);
          setEvaluation(null);
        }, 5000);
      }
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to submit answer');
    } finally {
      setLoading(false);
    }
  };

  if (!sessionId) {
    return (
      <Box sx={{ maxWidth: 600, mx: 'auto', mt: 4 }}>
        <Alert severity="info">
          Please start a session from the Faculty Panel first.
        </Alert>
      </Box>
    );
  }

  if (!session || !currentQuestion) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', mt: 4 }}>
        <CircularProgress />
      </Box>
    );
  }

  const progress = ((session.answers?.length || 0) / (session.questions?.length || 5)) * 100;

  return (
    <Box sx={{ maxWidth: 800, mx: 'auto', mt: 4 }}>
      <Card sx={{ mb: 2 }}>
        <CardContent>
          <Typography variant="h5" gutterBottom>
            👨‍🎓 Student: {session.student_name}
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Topic: {session.topic} | Difficulty: {session.difficulty_level}
          </Typography>
          <Box sx={{ mt: 2 }}>
            <Typography variant="body2" gutterBottom>
              Progress: Question {(session.answers?.length || 0) + 1} of {session.questions?.length || 5}
            </Typography>
            <LinearProgress variant="determinate" value={progress} />
          </Box>
        </CardContent>
      </Card>

      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
      )}

      {!showEvaluation ? (
        <Card>
          <CardContent>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
              <Typography variant="h6" sx={{ flexGrow: 1 }}>
                Question {(session.answers?.length || 0) + 1}
              </Typography>
              <Chip
                label={currentQuestion.difficulty}
                color={
                  currentQuestion.difficulty === 'easy'
                    ? 'success'
                    : currentQuestion.difficulty === 'medium'
                    ? 'warning'
                    : 'error'
                }
                size="small"
              />
            </Box>

            <Paper elevation={0} sx={{ p: 2, bgcolor: 'grey.50', mb: 3 }}>
              <Typography variant="body1">{currentQuestion.question_text}</Typography>
            </Paper>

            <form onSubmit={handleSubmit}>
              <TextField
                fullWidth
                multiline
                rows={6}
                label="Your Answer"
                value={answer}
                onChange={(e) => setAnswer(e.target.value)}
                placeholder="Type your answer here..."
                required
                disabled={loading}
              />

              <Button
                type="submit"
                variant="contained"
                fullWidth
                size="large"
                disabled={loading}
                sx={{ mt: 2 }}
              >
                {loading ? <CircularProgress size={24} color="inherit" /> : 'Submit Answer'}
              </Button>
            </form>
          </CardContent>
        </Card>
      ) : (
        <Card>
          <CardContent>
            <Typography variant="h6" gutterBottom color="primary">
              ✅ Evaluation
            </Typography>

            <Box sx={{ mb: 2 }}>
              <Typography variant="h4" color="primary">
                Score: {evaluation.score}/10
              </Typography>
            </Box>

            <Paper elevation={0} sx={{ p: 2, bgcolor: 'info.light', mb: 2 }}>
              <Typography variant="subtitle2" gutterBottom>
                Feedback:
              </Typography>
              <Typography variant="body2">{evaluation.feedback}</Typography>
            </Paper>

            {evaluation.missing_points && evaluation.missing_points.length > 0 && (
              <Paper elevation={0} sx={{ p: 2, bgcolor: 'warning.light' }}>
                <Typography variant="subtitle2" gutterBottom>
                  Missing Points:
                </Typography>
                <ul>
                  {evaluation.missing_points.map((point, idx) => (
                    <li key={idx}>
                      <Typography variant="body2">{point}</Typography>
                    </li>
                  ))}
                </ul>
              </Paper>
            )}

            <Alert severity="info" sx={{ mt: 2 }}>
              {session.answers?.length >= (session.questions?.length || 5) - 1
                ? 'Redirecting to results...'
                : 'Next question loading...'}
            </Alert>
          </CardContent>
        </Card>
      )}
    </Box>
  );
};

export default StudentPanel;

// Made with Bob
