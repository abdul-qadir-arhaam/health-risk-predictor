import React, { useState, useEffect } from 'react';
import api from '../services/api';
import toast from 'react-hot-toast';
import { 
  Apple, 
  Plus, 
  Calendar, 
  Target, 
  Download,
  Trash2,
  Play,
  Pause,
  CheckCircle,
  Clock,
  TrendingUp
} from 'lucide-react';

const DietPlan = () => {
  const [activeTab, setActiveTab] = useState('generate');
  const [loading, setLoading] = useState(false);
  const [dietPlans, setDietPlans] = useState([]);
  const [selectedPlan, setSelectedPlan] = useState(null);
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({
    goal: '',
    duration: '',
    target_weight: '',
    weight_change_per_week: '',
    dietary_preference: 'non_vegetarian', // vegetarian or non_vegetarian
    dietary_restrictions: [],
    allergies: [],
    disliked_foods: []
  });

  useEffect(() => {
    fetchDietPlans();
  }, []);

  const fetchDietPlans = async () => {
    try {
      setLoading(true);
      const response = await api.get('/diet');
      setDietPlans(response.data.diet_plans);
    } catch (error) {
      console.error('Error fetching diet plans:', error);
      toast.error('Failed to load diet plans');
    } finally {
      setLoading(false);
    }
  };

  const handleGenerateDietPlan = async (e) => {
    e.preventDefault();
    
    if (!formData.goal || !formData.duration) {
      toast.error('Please fill in all required fields');
      return;
    }

    try {
      setLoading(true);
      
      const response = await api.post('/diet', formData);
      
      const newPlan = response.data.diet_plan;
      setDietPlans(prev => [newPlan, ...prev]);
      setSelectedPlan(newPlan);
      setShowModal(true);
      
      // Reset form
      setFormData({
        goal: '',
        duration: '',
        target_weight: '',
        weight_change_per_week: '',
        dietary_preference: 'non_vegetarian',
        dietary_restrictions: [],
        allergies: [],
        disliked_foods: []
      });
      
      toast.success('Diet plan generated successfully!');
    } catch (error) {
      console.error('Error generating diet plan:', error);
      toast.error('Failed to generate diet plan');
    } finally {
      setLoading(false);
    }
  };

  const handleDeletePlan = async (planId) => {
    if (!window.confirm('Are you sure you want to delete this diet plan?')) {
      return;
    }

    try {
      await api.delete(`/diet/${planId}`);
      setDietPlans(prev => prev.filter(plan => plan.id !== planId));
      toast.success('Diet plan deleted successfully');
    } catch (error) {
      console.error('Error deleting diet plan:', error);
      toast.error('Failed to delete diet plan');
    }
  };

  const handleUpdateStatus = async (planId, newStatus) => {
    try {
      await api.put(`/diet/${planId}`, {
        status: newStatus
      });
      
      setDietPlans(prev => prev.map(plan => 
        plan.id === planId 
          ? { ...plan, status: newStatus }
          : plan
      ));
      
      toast.success(`Diet plan ${newStatus} successfully`);
    } catch (error) {
      console.error('Error updating diet plan:', error);
      toast.error('Failed to update diet plan');
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'active': return 'text-green-600 bg-green-50 border-green-200';
      case 'completed': return 'text-blue-600 bg-blue-50 border-blue-200';
      case 'paused': return 'text-yellow-600 bg-yellow-50 border-yellow-200';
      case 'cancelled': return 'text-red-600 bg-red-50 border-red-200';
      default: return 'text-gray-600 bg-gray-50 border-gray-200';
    }
  };

  const getGoalColor = (goal) => {
    switch (goal) {
      case 'lose_weight': return 'text-red-600 bg-red-50 border-red-200';
      case 'gain_weight': return 'text-green-600 bg-green-50 border-green-200';
      case 'maintain_weight': return 'text-blue-600 bg-blue-50 border-blue-200';
      case 'build_muscle': return 'text-purple-600 bg-purple-50 border-purple-200';
      case 'improve_health': return 'text-orange-600 bg-orange-50 border-orange-200';
      default: return 'text-gray-600 bg-gray-50 border-gray-200';
    }
  };

  const getProgressPercentage = (plan) => {
    const startDate = new Date(plan.start_date);
    const endDate = new Date(plan.end_date);
    const currentDate = new Date();
    
    const totalDays = Math.ceil((endDate - startDate) / (1000 * 60 * 60 * 24));
    const elapsedDays = Math.ceil((currentDate - startDate) / (1000 * 60 * 60 * 24));
    
    return Math.min(100, Math.max(0, (elapsedDays / totalDays) * 100));
  };

  return (
    <div className="p-6 pt-20">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">AI Diet Plan Generator</h1>
        <p className="text-gray-600">Get personalized diet plans based on your health goals and preferences.</p>
      </div>

      {/* Tabs */}
      <div className="mb-6">
        <div className="border-b border-gray-200">
          <nav className="-mb-px flex space-x-8">
            <button
              onClick={() => setActiveTab('generate')}
              className={`py-2 px-1 border-b-2 font-medium text-sm ${
                activeTab === 'generate'
                  ? 'border-primary-500 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              Generate Plan
            </button>
            <button
              onClick={() => setActiveTab('plans')}
              className={`py-2 px-1 border-b-2 font-medium text-sm ${
                activeTab === 'plans'
                  ? 'border-primary-500 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              My Diet Plans
            </button>
          </nav>
        </div>
      </div>

      {/* Generate Diet Plan Tab */}
      {activeTab === 'generate' && (
        <div className="card">
          <div className="flex items-center space-x-3 mb-6">
            <div className="p-3 bg-green-100 rounded-lg">
              <Apple className="w-6 h-6 text-green-600" />
            </div>
            <div>
              <h2 className="text-xl font-semibold text-gray-900">Generate New Diet Plan</h2>
              <p className="text-gray-600">Create a personalized diet plan based on your goals and preferences</p>
            </div>
          </div>

          <form onSubmit={handleGenerateDietPlan} className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {/* Goal and Duration */}
              <div className="space-y-4">
                <h3 className="text-lg font-medium text-gray-900">Plan Details</h3>
                
                <div>
                  <label className="label">Goal *</label>
                  <select
                    name="goal"
                    value={formData.goal}
                    onChange={(e) => setFormData({...formData, goal: e.target.value})}
                    className="input-field"
                    required
                  >
                    <option value="">Select your goal</option>
                    <option value="lose_weight">Lose Weight</option>
                    <option value="gain_weight">Gain Weight</option>
                    <option value="maintain_weight">Maintain Weight</option>
                    <option value="build_muscle">Build Muscle</option>
                    <option value="improve_health">Improve Health</option>
                  </select>
                </div>

                <div>
                  <label className="label">Duration (weeks) *</label>
                  <input
                    type="number"
                    name="duration"
                    value={formData.duration}
                    onChange={(e) => setFormData({...formData, duration: e.target.value})}
                    className="input-field"
                    min="1"
                    max="52"
                    required
                  />
                </div>

                <div>
                  <label className="label">Target Weight (kg)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="target_weight"
                    value={formData.target_weight}
                    onChange={(e) => setFormData({...formData, target_weight: e.target.value})}
                    className="input-field"
                    placeholder="Optional"
                  />
                </div>

                <div>
                  <label className="label">Weight Change per Week (kg)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="weight_change_per_week"
                    value={formData.weight_change_per_week}
                    onChange={(e) => setFormData({...formData, weight_change_per_week: e.target.value})}
                    className="input-field"
                    placeholder="Optional"
                  />
                </div>
              </div>

              {/* Preferences */}
              <div className="space-y-4">
                <h3 className="text-lg font-medium text-gray-900">Preferences</h3>
                
                <div>
                  <label className="label">Dietary Preference</label>
                  <div className="flex space-x-4">
                    <label className="flex items-center">
                      <input
                        type="radio"
                        name="dietary_preference"
                        value="vegetarian"
                        checked={formData.dietary_preference === 'vegetarian'}
                        onChange={(e) => setFormData({...formData, dietary_preference: e.target.value})}
                        className="mr-2"
                      />
                      <span className="text-sm text-gray-700">Vegetarian</span>
                    </label>
                    <label className="flex items-center">
                      <input
                        type="radio"
                        name="dietary_preference"
                        value="non_vegetarian"
                        checked={formData.dietary_preference === 'non_vegetarian'}
                        onChange={(e) => setFormData({...formData, dietary_preference: e.target.value})}
                        className="mr-2"
                      />
                      <span className="text-sm text-gray-700">Non-Vegetarian</span>
                    </label>
                  </div>
                </div>
                
                <div>
                  <label className="label">Dietary Restrictions</label>
                  <textarea
                    name="dietary_restrictions"
                    value={formData.dietary_restrictions.join(', ')}
                    onChange={(e) => setFormData({
                      ...formData, 
                      dietary_restrictions: e.target.value.split(',').map(item => item.trim()).filter(item => item)
                    })}
                    className="input-field"
                    rows={3}
                    placeholder="e.g., gluten-free, dairy-free, vegetarian"
                  />
                </div>

                <div>
                  <label className="label">Food Allergies</label>
                  <textarea
                    name="allergies"
                    value={formData.allergies.join(', ')}
                    onChange={(e) => setFormData({
                      ...formData, 
                      allergies: e.target.value.split(',').map(item => item.trim()).filter(item => item)
                    })}
                    className="input-field"
                    rows={2}
                    placeholder="e.g., nuts, shellfish, eggs"
                  />
                </div>

                <div>
                  <label className="label">Disliked Foods</label>
                  <textarea
                    name="disliked_foods"
                    value={formData.disliked_foods.join(', ')}
                    onChange={(e) => setFormData({
                      ...formData, 
                      disliked_foods: e.target.value.split(',').map(item => item.trim()).filter(item => item)
                    })}
                    className="input-field"
                    rows={2}
                    placeholder="e.g., mushrooms, olives, spicy food"
                  />
                </div>
              </div>
            </div>

            <div className="flex justify-end">
              <button
                type="submit"
                disabled={loading}
                className="btn-success flex items-center space-x-2"
              >
                {loading ? (
                  <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                ) : (
                  <Plus className="w-4 h-4" />
                )}
                <span>{loading ? 'Generating...' : 'Generate Diet Plan'}</span>
              </button>
            </div>
          </form>
        </div>
      )}

      {/* My Diet Plans Tab */}
      {activeTab === 'plans' && (
        <div className="space-y-6">
          <div className="flex items-center justify-between">
            <h2 className="text-xl font-semibold text-gray-900">My Diet Plans</h2>
          </div>

          {loading ? (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {[...Array(6)].map((_, i) => (
                <div key={i} className="card animate-pulse">
                  <div className="h-48 bg-gray-200 rounded-lg mb-4"></div>
                  <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
                  <div className="h-3 bg-gray-200 rounded w-1/2"></div>
                </div>
              ))}
            </div>
          ) : dietPlans.length > 0 ? (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {dietPlans.map((plan) => (
                <div key={plan.id} className="card hover:shadow-lg transition-shadow">
                  <div className="flex items-start justify-between mb-4">
                    <div className="flex-1">
                      <h3 className="text-lg font-semibold text-gray-900 mb-2">
                        {plan.name}
                      </h3>
                      <p className="text-sm text-gray-600 mb-3">
                        {plan.duration} weeks • {plan.goal.replace('_', ' ')}
                      </p>
                    </div>
                    <span className={`px-2 py-1 rounded-full text-xs font-medium border ${getStatusColor(plan.status)}`}>
                      {plan.status}
                    </span>
                  </div>

                  <div className="space-y-3 mb-4">
                    <div className="flex items-center justify-between text-sm">
                      <span className="text-gray-600">Progress</span>
                      <span className="font-medium">{Math.round(getProgressPercentage(plan))}%</span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div 
                        className="bg-primary-600 h-2 rounded-full transition-all duration-300"
                        style={{ width: `${getProgressPercentage(plan)}%` }}
                      ></div>
                    </div>
                  </div>

                  <div className="flex flex-wrap gap-2 mb-4">
                    <span className={`px-2 py-1 rounded-full text-xs font-medium border ${getGoalColor(plan.goal)}`}>
                      {plan.goal.replace('_', ' ')}
                    </span>
                    {plan.is_ai_generated && (
                      <span className="px-2 py-1 rounded-full text-xs font-medium border text-blue-600 bg-blue-50 border-blue-200">
                        AI Generated
                      </span>
                    )}
                  </div>

                  <div className="flex items-center justify-between">
                    <button
                      onClick={() => {
                        setSelectedPlan(plan);
                        setShowModal(true);
                      }}
                      className="btn-primary text-sm"
                    >
                      View Plan
                    </button>
                    <div className="flex items-center space-x-2">
                      {plan.status === 'active' && (
                        <button
                          onClick={() => handleUpdateStatus(plan.id, 'paused')}
                          className="p-2 text-yellow-500 hover:text-yellow-600 transition-colors"
                          title="Pause plan"
                        >
                          <Pause className="w-4 h-4" />
                        </button>
                      )}
                      {plan.status === 'paused' && (
                        <button
                          onClick={() => handleUpdateStatus(plan.id, 'active')}
                          className="p-2 text-green-500 hover:text-green-600 transition-colors"
                          title="Resume plan"
                        >
                          <Play className="w-4 h-4" />
                        </button>
                      )}
                      <button
                        onClick={() => handleDeletePlan(plan.id)}
                        className="p-2 text-gray-400 hover:text-red-500 transition-colors"
                        title="Delete plan"
                      >
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-12">
              <Apple className="w-16 h-16 mx-auto text-gray-300 mb-4" />
              <h3 className="text-lg font-medium text-gray-900 mb-2">No diet plans yet</h3>
              <p className="text-gray-600 mb-4">Generate your first personalized diet plan!</p>
              <button
                onClick={() => setActiveTab('generate')}
                className="btn-primary"
              >
                Generate Diet Plan
              </button>
            </div>
          )}
        </div>
      )}

      {/* Diet Plan Modal */}
      {showModal && selectedPlan && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg max-w-6xl w-full max-h-[90vh] overflow-y-auto">
            <div className="p-6">
              <div className="flex items-start justify-between mb-6">
                <div>
                  <h2 className="text-2xl font-bold text-gray-900 mb-2">{selectedPlan.name}</h2>
                  <div className="flex items-center space-x-4 text-sm text-gray-600">
                    <span className="flex items-center space-x-1">
                      <Target className="w-4 h-4" />
                      <span>{selectedPlan.goal.replace('_', ' ')}</span>
                    </span>
                    <span className="flex items-center space-x-1">
                      <Calendar className="w-4 h-4" />
                      <span>{selectedPlan.duration} weeks</span>
                    </span>
                    <span className="flex items-center space-x-1">
                      <TrendingUp className="w-4 h-4" />
                      <span>{selectedPlan.daily_calories} cal/day</span>
                    </span>
                  </div>
                </div>
                <button
                  onClick={() => setShowModal(false)}
                  className="text-gray-400 hover:text-gray-600"
                >
                  <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                  </svg>
                </button>
              </div>

              {/* Nutritional Targets */}
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
                <div className="text-center p-4 bg-gray-50 rounded-lg">
                  <p className="text-2xl font-bold text-gray-900">{selectedPlan.daily_calories}</p>
                  <p className="text-sm text-gray-600">Daily Calories</p>
                </div>
                <div className="text-center p-4 bg-gray-50 rounded-lg">
                  <p className="text-2xl font-bold text-gray-900">{selectedPlan.daily_protein}g</p>
                  <p className="text-sm text-gray-600">Protein</p>
                </div>
                <div className="text-center p-4 bg-gray-50 rounded-lg">
                  <p className="text-2xl font-bold text-gray-900">{selectedPlan.daily_carbs}g</p>
                  <p className="text-sm text-gray-600">Carbs</p>
                </div>
                <div className="text-center p-4 bg-gray-50 rounded-lg">
                  <p className="text-2xl font-bold text-gray-900">{selectedPlan.daily_fat}g</p>
                  <p className="text-sm text-gray-600">Fat</p>
                </div>
              </div>

              {/* Weekly Meal Plan */}
              <div className="mb-8">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">Weekly Meal Plan</h3>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {selectedPlan.meal_plan?.map((day, index) => (
                    <div key={index} className="border border-gray-200 rounded-lg p-4">
                      <h4 className="font-semibold text-gray-900 mb-3">Day {day.day}</h4>
                      <div className="space-y-2">
                        <div>
                          <span className="text-sm font-medium text-gray-600">Breakfast:</span>
                          <p className="text-sm text-gray-800">
                            {typeof day.meals.breakfast === 'string' 
                              ? day.meals.breakfast 
                              : day.meals.breakfast?.name || 'N/A'
                            }
                          </p>
                          {typeof day.meals.breakfast === 'object' && day.meals.breakfast?.description && (
                            <p className="text-xs text-gray-600 mt-1">{day.meals.breakfast.description}</p>
                          )}
                        </div>
                        <div>
                          <span className="text-sm font-medium text-gray-600">Lunch:</span>
                          <p className="text-sm text-gray-800">
                            {typeof day.meals.lunch === 'string' 
                              ? day.meals.lunch 
                              : day.meals.lunch?.name || 'N/A'
                            }
                          </p>
                          {typeof day.meals.lunch === 'object' && day.meals.lunch?.description && (
                            <p className="text-xs text-gray-600 mt-1">{day.meals.lunch.description}</p>
                          )}
                        </div>
                        <div>
                          <span className="text-sm font-medium text-gray-600">Dinner:</span>
                          <p className="text-sm text-gray-800">
                            {typeof day.meals.dinner === 'string' 
                              ? day.meals.dinner 
                              : day.meals.dinner?.name || 'N/A'
                            }
                          </p>
                          {typeof day.meals.dinner === 'object' && day.meals.dinner?.description && (
                            <p className="text-xs text-gray-600 mt-1">{day.meals.dinner.description}</p>
                          )}
                        </div>
                        <div>
                          <span className="text-sm font-medium text-gray-600">Snacks:</span>
                          <p className="text-sm text-gray-800">
                            {typeof day.meals.snacks === 'string' 
                              ? day.meals.snacks 
                              : day.meals.snacks?.name || 'N/A'
                            }
                          </p>
                          {typeof day.meals.snacks === 'object' && day.meals.snacks?.description && (
                            <p className="text-xs text-gray-600 mt-1">{day.meals.snacks.description}</p>
                          )}
                        </div>
                      </div>
                      <div className="mt-3 pt-3 border-t border-gray-200">
                        <span className="text-sm font-medium text-gray-600">Total Calories:</span>
                        <span className="text-sm font-bold text-gray-900 ml-2">
                          {day.total_calories || day.calories || 'N/A'}
                        </span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Recommendations */}
              {selectedPlan.recommendations?.length > 0 && (
                <div className="mb-8">
                  <h3 className="text-lg font-semibold text-gray-900 mb-4">Recommendations</h3>
                  <ul className="space-y-2">
                    {selectedPlan.recommendations.map((rec, index) => (
                      <li key={index} className="flex items-start space-x-2">
                        <CheckCircle className="w-5 h-5 text-green-500 mt-0.5 flex-shrink-0" />
                        <span className="text-gray-700">{rec}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              <div className="flex justify-end space-x-4">
                <button
                  onClick={() => {
                    // Download PDF functionality would go here
                    toast.success('PDF download feature coming soon!');
                  }}
                  className="btn-secondary flex items-center space-x-2"
                >
                  <Download className="w-4 h-4" />
                  <span>Download PDF</span>
                </button>
                <button
                  onClick={() => setShowModal(false)}
                  className="btn-primary"
                >
                  Close
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default DietPlan;


