import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Box,
  Card,
  CardContent,
  Typography,
  CircularProgress,
  Alert,
  Button,
  Paper,
  Divider,
  Chip,
  Grid,
} from '@mui/material';
import { getResults } from '../services/api';

const ResultsPage = () => {
  const { sessionId } = useParams();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [results, setResults] = useState(null);

  useEffect(() => {
    loadResults();
  }, [sessionId]);

  const loadResults = async () => {
    try {
      const data = await getResults(sessionId);
      setResults(data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to load results');
    } finally {
      setLoading(false);
    }
  };

  const getScoreColor = (score) => {
    if (score >= 8) return 'success';
    if (score >= 6) return 'warning';
    return 'error';
  };

  const getGrade = (score) => {
    if (score >= 9) return 'A+';
    if (score >= 8) return 'A';
    if (score >= 7) return 'B+';
    if (score >= 6) return 'B';
    if (score >= 5) return 'C';
    return 'D';
  };

  if (loading) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', mt: 4 }}>
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return (
      <Box sx={{ maxWidth: 600, mx: 'auto', mt: 4 }}>
        <Alert severity="error">{error}</Alert>
      </Box>
    );
  }

  return (
    <Box sx={{ maxWidth: 1000, mx: 'auto', mt: 4 }}>
      {/* Header Card */}
      <Card sx={{ mb: 3, bgcolor: 'primary.main', color: 'white' }}>
        <CardContent>
          <Typography variant="h4" gutterBottom>
            🎓 Viva Examination Results
          </Typography>
          <Typography variant="h6">Student: {results.student_name}</Typography>
          <Typography variant="body1">Topic: {results.topic}</Typography>
        </CardContent>
      </Card>

      {/* Score Summary Card */}
      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Grid container spacing={3} alignItems="center">
            <Grid item xs={12} md={6}>
              <Typography variant="h3" color={getScoreColor(results.final_score)}>
                {results.final_score}/10
              </Typography>
              <Typography variant="h5" color="text.secondary">
                Final Score
              </Typography>
            </Grid>
            <Grid item xs={12} md={6}>
              <Box sx={{ textAlign: { xs: 'left', md: 'right' } }}>
                <Chip
                  label={`Grade: ${getGrade(results.final_score)}`}
                  color={getScoreColor(results.final_score)}
                  sx={{ fontSize: '1.2rem', p: 2 }}
                />
                <Typography variant="body2" sx={{ mt: 1 }}>
                  Questions Answered: {results.questions_answered}
                </Typography>
              </Box>
            </Grid>
          </Grid>
        </CardContent>
      </Card>

      {/* Performance Summary */}
      <Card sx={{ mb: 3 }}>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            📊 Performance Summary
          </Typography>
          <Box sx={{ mt: 2 }}>
            {results.detailed_feedback.map((item, index) => {
              const scorePercent = (item.score / 10) * 100;
              return (
                <Box key={index} sx={{ mb: 1 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 0.5 }}>
                    <Typography variant="body2">Question {index + 1}</Typography>
                    <Typography variant="body2" fontWeight="bold">
                      {item.score}/10
                    </Typography>
                  </Box>
                  <Box
                    sx={{
                      width: '100%',
                      height: 8,
                      bgcolor: 'grey.200',
                      borderRadius: 1,
                      overflow: 'hidden',
                    }}
                  >
                    <Box
                      sx={{
                        width: `${scorePercent}%`,
                        height: '100%',
                        bgcolor:
                          item.score >= 8
                            ? 'success.main'
                            : item.score >= 6
                            ? 'warning.main'
                            : 'error.main',
                      }}
                    />
                  </Box>
                </Box>
              );
            })}
          </Box>
        </CardContent>
      </Card>

      {/* Detailed Transcript */}
      <Typography variant="h5" gutterBottom sx={{ mt: 4, mb: 2 }}>
        📝 Complete Transcript
      </Typography>

      {results.detailed_feedback.map((item, index) => (
        <Card key={index} sx={{ mb: 2 }}>
          <CardContent>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
              <Typography variant="h6" sx={{ flexGrow: 1 }}>
                Question {index + 1}
              </Typography>
              <Chip
                label={`${item.score}/10`}
                color={getScoreColor(item.score)}
                size="small"
              />
            </Box>

            <Paper elevation={0} sx={{ p: 2, bgcolor: 'grey.50', mb: 2 }}>
              <Typography variant="subtitle2" color="primary" gutterBottom>
                Question:
              </Typography>
              <Typography variant="body2">{item.question}</Typography>
            </Paper>

            <Paper elevation={0} sx={{ p: 2, bgcolor: 'info.light', mb: 2 }}>
              <Typography variant="subtitle2" color="primary" gutterBottom>
                Your Answer:
              </Typography>
              <Typography variant="body2">{item.answer}</Typography>
            </Paper>

            <Divider sx={{ my: 2 }} />

            <Typography variant="subtitle2" color="primary" gutterBottom>
              Feedback:
            </Typography>
            <Typography variant="body2" paragraph>
              {item.feedback}
            </Typography>

            {item.missing_points && item.missing_points.length > 0 && (
              <Paper elevation={0} sx={{ p: 2, bgcolor: 'warning.light', mt: 2 }}>
                <Typography variant="subtitle2" color="error" gutterBottom>
                  Missing Points:
                </Typography>
                <ul style={{ margin: 0, paddingLeft: 20 }}>
                  {item.missing_points.map((point, idx) => (
                    <li key={idx}>
                      <Typography variant="body2">{point}</Typography>
                    </li>
                  ))}
                </ul>
              </Paper>
            )}
          </CardContent>
        </Card>
      ))}

      {/* Action Buttons */}
      <Box sx={{ display: 'flex', gap: 2, mt: 4, mb: 4 }}>
        <Button variant="contained" onClick={() => navigate('/')} fullWidth>
          Start New Session
        </Button>
        <Button variant="outlined" onClick={() => window.print()} fullWidth>
          Print Results
        </Button>
      </Box>
    </Box>
  );
};

export default ResultsPage;

// Made with Bob
