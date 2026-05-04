import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import { AppBar, Toolbar, Typography, Container, Box, Button } from '@mui/material';
import CssBaseline from '@mui/material/CssBaseline';
import FacultyPanel from './components/FacultyPanel';
import StudentPanel from './components/StudentPanel';
import ResultsPage from './components/ResultsPage';

const theme = createTheme({
  palette: {
    primary: {
      main: '#1976d2',
    },
    secondary: {
      main: '#dc004e',
    },
  },
});

function App() {
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Router>
        <Box sx={{ flexGrow: 1 }}>
          <AppBar position="static">
            <Toolbar>
              <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
                🤖 Adaptive Viva Examiner
              </Typography>
              <Button color="inherit" component={Link} to="/">
                Faculty
              </Button>
              <Button color="inherit" component={Link} to="/student">
                Student
              </Button>
            </Toolbar>
          </AppBar>
          
          <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
            <Routes>
              <Route path="/" element={<FacultyPanel />} />
              <Route path="/student" element={<StudentPanel />} />
              <Route path="/student/:sessionId" element={<StudentPanel />} />
              <Route path="/results/:sessionId" element={<ResultsPage />} />
            </Routes>
          </Container>
        </Box>
      </Router>
    </ThemeProvider>
  );
}

export default App;

// Made with Bob
