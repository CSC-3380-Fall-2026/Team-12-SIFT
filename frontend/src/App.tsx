import './App.css';
import { HashRouter as Router, Route, Routes } from 'react-router-dom';

import { Workspace } from './pages/Workspace';
import { Home } from './pages/Home';
import { Login } from './pages/Login';
import { Register } from './pages/Register';
import { MainHome } from './pages/MainHome';
import { Settings } from './pages/Settings';

import { AppLayout } from './AppLayout';
import { ProtectedRoute } from './components/ProtectedRoute';

//routing for the site navbar is here
//uses app layout to decide what goes where
function App() {
 
  return (
    // this router is important b/c it ensures all of these share the navbar
    <Router>
      <Routes>
        <Route element={<AppLayout />}>
          {/* public routes here */}
          <Route path="/mainhome" element={<MainHome />} />
          <Route path="/login" element={<Login />} />
           <Route path="/workspace" element={<Workspace />} />
          <Route path="/register" element={<Register />} />
          {/* protected routes here (must have valid JWT session) */}
          <Route element={<ProtectedRoute />}>
            <Route path="/" element={<Home />} />
           
            <Route path="/settings" element={<Settings />} />
          </Route>
        </Route>
      </Routes>
    </Router>
  );
}

export default App;