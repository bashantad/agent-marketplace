import { Routes, Route, Navigate } from 'react-router-dom'
import { useAuth } from './contexts/AuthContext'
import Navbar from './components/Navbar'
import HomePage from './pages/HomePage'
import MarketplacePage from './pages/MarketplacePage'
import AgentDetailPage from './pages/AgentDetailPage'
import AgentFormPage from './pages/AgentFormPage'
import DashboardPage from './pages/DashboardPage'
import InstalledAgentsPage from './pages/InstalledAgentsPage'
import LoginPage from './pages/LoginPage'
import SignupPage from './pages/SignupPage'

function ProtectedRoute({ children }) {
  const { user, loading } = useAuth()
  if (loading) return <p className="text-center mt-5">Loading...</p>
  if (!user) return <Navigate to="/login" />
  return children
}

export default function App() {
  return (
    <>
      <Navbar />
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/marketplace" element={<MarketplacePage />} />
        <Route path="/agents/:id" element={<AgentDetailPage />} />
        <Route path="/login" element={<LoginPage />} />
        <Route path="/signup" element={<SignupPage />} />
        <Route path="/agents/new" element={
          <ProtectedRoute><AgentFormPage /></ProtectedRoute>
        } />
        <Route path="/agents/:id/edit" element={
          <ProtectedRoute><AgentFormPage /></ProtectedRoute>
        } />
        <Route path="/dashboard" element={
          <ProtectedRoute><DashboardPage /></ProtectedRoute>
        } />
        <Route path="/installed" element={
          <ProtectedRoute><InstalledAgentsPage /></ProtectedRoute>
        } />
      </Routes>
    </>
  )
}
