import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom';
import './App.css';
import Chat from './pages/Chat';
import Dashboard from './pages/Dashboard';
import LeadList from './pages/LeadList';
import { Sparkles, LayoutDashboard, Users, MessageCircle } from 'lucide-react';

function App() {
  return (
    <BrowserRouter>
      <div className="flex flex-col h-screen bg-gray-50">
        <header className="bg-gradient-to-r from-terracotta via-mustard to-golden text-white shadow-xl" style={{ boxShadow: '0 4px 20px rgba(205, 92, 92, 0.3)' }}>
          <div className="px-6 py-4">
            <div className="flex items-center gap-3 mb-4">
              <div className="p-2 bg-white/20 rounded-lg backdrop-blur-sm shadow-lg">
                <Sparkles className="w-8 h-8" />
              </div>
              <div>
                <h1 className="text-2xl font-bold">Aria AI Copilot</h1>
                <p className="text-sm text-white/90">Sistema de Gestão de Leads Inteligente</p>
              </div>
            </div>
            
            <nav className="flex gap-2">
              <NavLink
                to="/"
                className={({ isActive }) =>
                  `flex items-center gap-2 px-4 py-2 rounded-lg font-medium transition-all duration-200 ${
                    isActive
                      ? 'bg-white text-terracotta shadow-lg transform scale-105'
                      : 'bg-white/10 text-white hover:bg-white/20 hover:shadow-md'
                  }`
                }
              >
                <LayoutDashboard className="w-4 h-4" />
                Dashboard
              </NavLink>
              <NavLink
                to="/leads"
                className={({ isActive }) =>
                  `flex items-center gap-2 px-4 py-2 rounded-lg font-medium transition-all duration-200 ${
                    isActive
                      ? 'bg-white text-mustard shadow-lg transform scale-105'
                      : 'bg-white/10 text-white hover:bg-white/20 hover:shadow-md'
                  }`
                }
              >
                <Users className="w-4 h-4" />
                Leads
              </NavLink>
              <NavLink
                to="/chat"
                className={({ isActive }) =>
                  `flex items-center gap-2 px-4 py-2 rounded-lg font-medium transition-all duration-200 ${
                    isActive
                      ? 'bg-white text-golden shadow-lg transform scale-105'
                      : 'bg-white/10 text-white hover:bg-white/20 hover:shadow-md'
                  }`
                }
              >
                <MessageCircle className="w-4 h-4" />
                Chat
              </NavLink>
            </nav>
          </div>
        </header>

        <div className="flex-1 overflow-hidden">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/leads" element={<LeadList />} />
            <Route path="/chat" element={<Chat />} />
          </Routes>
        </div>
      </div>
    </BrowserRouter>
  );
}

export default App;
