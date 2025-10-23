import React from 'react';
import { NavLink } from 'react-router-dom';
import { 
  LayoutDashboard, 
  User, 
  ChefHat, 
  Apple, 
  FileText, 
  Activity,
  TrendingUp,
  Brain
} from 'lucide-react';

const Sidebar = () => {
  const navItems = [
    { path: '/dashboard', icon: LayoutDashboard, label: 'Dashboard' },
    { path: '/profile', icon: User, label: 'Profile' },
    { path: '/health-prediction', icon: Brain, label: 'Health Prediction' },
    { path: '/recipes', icon: ChefHat, label: 'Recipes' },
    { path: '/diet-plan', icon: Apple, label: 'Diet Plan' },
    { path: '/reports', icon: FileText, label: 'Reports' },
  ];

  return (
    <aside className="fixed left-0 top-16 bottom-0 w-64 bg-white shadow-lg border-r border-gray-200 z-30">
      <nav className="p-4">
        <ul className="space-y-2">
          {navItems.map((item) => {
            const Icon = item.icon;
            return (
              <li key={item.path}>
                <NavLink
                  to={item.path}
                  className={({ isActive }) =>
                    `sidebar-link ${isActive ? 'active' : ''}`
                  }
                >
                  <Icon size={20} className="mr-3" />
                  {item.label}
                </NavLink>
              </li>
            );
          })}
        </ul>
        
        <div className="mt-8 pt-6 border-t border-gray-200">
          <div className="flex items-center space-x-3 p-3 bg-health-50 rounded-lg">
            <div className="w-10 h-10 bg-health-100 rounded-full flex items-center justify-center">
              <Activity size={20} className="text-health-600" />
            </div>
            <div>
              <p className="text-sm font-medium text-health-800">Health Score</p>
              <p className="text-xs text-health-600">Track your progress</p>
            </div>
          </div>
        </div>
      </nav>
    </aside>
  );
};

export default Sidebar;


