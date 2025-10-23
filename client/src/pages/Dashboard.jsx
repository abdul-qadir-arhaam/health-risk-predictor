import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import api from '../services/api';
import toast from 'react-hot-toast';
import { 
  Activity, 
  TrendingUp, 
  Cloud, 
  Users, 
  ChefHat, 
  Apple, 
  FileText,
  AlertTriangle,
  CheckCircle,
  Clock,
  MapPin,
  Brain,
  Zap
} from 'lucide-react';
import { HealthScoreChart, RiskComparisonChart, HealthScoreDoughnut } from '../components/Chart';
import FoodRecommendationPanel from '../components/FoodRecommendationPanel';

const Dashboard = () => {
  const [dashboardData, setDashboardData] = useState({
    latestPrediction: null,
    predictionHistory: [],
    weatherRisks: null,
    communityComparison: null,
    profile: null
  });
  const [loading, setLoading] = useState(true);
  const [generatingPrediction, setGeneratingPrediction] = useState(false);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      
      // Fetch all dashboard data in parallel
      const [
        profileResponse,
        latestPredictionResponse,
        predictionHistoryResponse,
        weatherResponse,
        communityResponse
      ] = await Promise.allSettled([
        api.get('/profile'),
        api.get('/predict/latest'),
        api.get('/predict/history?per_page=10'),
        api.get('/weather'),
        api.get('/community')
      ]);

      setDashboardData({
        profile: profileResponse.status === 'fulfilled' ? profileResponse.value.data : null,
        latestPrediction: latestPredictionResponse.status === 'fulfilled' ? latestPredictionResponse.value.data.prediction : null,
        predictionHistory: predictionHistoryResponse.status === 'fulfilled' ? predictionHistoryResponse.value.data.predictions : [],
        weatherRisks: weatherResponse.status === 'fulfilled' ? weatherResponse.value.data : null,
        communityComparison: communityResponse.status === 'fulfilled' ? communityResponse.value.data.community_comparison : null
      });
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
      toast.error('Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  const generatePrediction = async () => {
    try {
      setGeneratingPrediction(true);
      const response = await api.post('/predict');
      const newPrediction = response.data.prediction;
      
      // Update dashboard data with new prediction
      setDashboardData(prev => ({
        ...prev,
        latestPrediction: newPrediction,
        predictionHistory: [newPrediction, ...prev.predictionHistory.slice(0, 9)]
      }));
      
      toast.success('Health prediction generated successfully!');
    } catch (error) {
      console.error('Error generating prediction:', error);
      if (error.response?.status === 400) {
        toast.error('Please complete your profile first to generate predictions');
      } else {
        toast.error('Failed to generate prediction');
      }
    } finally {
      setGeneratingPrediction(false);
    }
  };

  const getRiskColor = (risk) => {
    switch (risk?.toLowerCase()) {
      case 'low': return 'text-green-600 bg-green-50 border-green-200';
      case 'medium': return 'text-yellow-600 bg-yellow-50 border-yellow-200';
      case 'high': return 'text-red-600 bg-red-50 border-red-200';
      default: return 'text-gray-600 bg-gray-50 border-gray-200';
    }
  };

  const getScoreColor = (score) => {
    if (score >= 80) return 'text-green-600 bg-green-50 border-green-200';
    if (score >= 60) return 'text-yellow-600 bg-yellow-50 border-yellow-200';
    return 'text-red-600 bg-red-50 border-red-200';
  };

  if (loading) {
    return (
      <div className="p-6">
        <div className="animate-pulse">
          <div className="h-8 bg-gray-200 rounded w-1/4 mb-6"></div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            {[...Array(4)].map((_, i) => (
              <div key={i} className="h-32 bg-gray-200 rounded-lg"></div>
            ))}
          </div>
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="h-96 bg-gray-200 rounded-lg"></div>
            <div className="h-96 bg-gray-200 rounded-lg"></div>
          </div>
        </div>
      </div>
    );
  }

  const { latestPrediction, predictionHistory, weatherRisks, communityComparison, profile } = dashboardData;

  return (
    <div className="p-6 pt-20">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Dashboard</h1>
        <p className="text-gray-600">Welcome back! Here's your health overview.</p>
      </div>

      {/* Quick Stats */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <div className="card">
          <div className="flex items-center">
            <div className="p-3 bg-health-100 rounded-lg">
              <Activity className="w-6 h-6 text-health-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Health Score</p>
              <p className={`text-2xl font-bold ${getScoreColor(latestPrediction?.health_score)}`}>
                {latestPrediction?.health_score || 'N/A'}
              </p>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="flex items-center">
            <div className="p-3 bg-primary-100 rounded-lg">
              <TrendingUp className="w-6 h-6 text-primary-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Lifestyle Score</p>
              <p className={`text-2xl font-bold ${getScoreColor(latestPrediction?.lifestyle_score)}`}>
                {latestPrediction?.lifestyle_score || 'N/A'}
              </p>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="flex items-center">
            <div className="p-3 bg-blue-100 rounded-lg">
              <Cloud className="w-6 h-6 text-blue-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Weather Risk</p>
              <p className={`text-lg font-bold ${getRiskColor(weatherRisks?.health_analysis?.overall_risk_level)}`}>
                {weatherRisks?.health_analysis?.overall_risk_level || 'Unknown'}
              </p>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="flex items-center">
            <div className="p-3 bg-purple-100 rounded-lg">
              <Users className="w-6 h-6 text-purple-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Community Rank</p>
              <p className="text-2xl font-bold text-purple-600">
                {communityComparison?.overall?.better_than_percentage || 'N/A'}%
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
        {/* Health Trends Chart */}
        <div className="lg:col-span-2 card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Health Score Trends</h3>
          {predictionHistory.length > 0 ? (
            <HealthScoreChart data={predictionHistory} />
          ) : (
            <div className="h-64 flex items-center justify-center text-gray-500">
              <div className="text-center">
                <Activity className="w-12 h-12 mx-auto mb-4 text-gray-300" />
                <p>No prediction history available</p>
                <Link to="/profile" className="text-primary-600 hover:text-primary-700 mt-2 inline-block">
                  Complete your profile to get predictions
                </Link>
              </div>
            </div>
          )}
        </div>

        {/* Current Scores */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Current Scores</h3>
          {latestPrediction ? (
            <div className="space-y-4">
              <HealthScoreDoughnut 
                healthScore={latestPrediction.health_score} 
                lifestyleScore={latestPrediction.lifestyle_score} 
              />
              <div className="space-y-2">
                <div className="flex justify-between items-center">
                  <span className="text-sm text-gray-600">Health Score</span>
                  <span className={`px-2 py-1 rounded-full text-xs font-medium ${getScoreColor(latestPrediction.health_score)}`}>
                    {latestPrediction.health_score}/100
                  </span>
                </div>
                <div className="flex justify-between items-center">
                  <span className="text-sm text-gray-600">Lifestyle Score</span>
                  <span className={`px-2 py-1 rounded-full text-xs font-medium ${getScoreColor(latestPrediction.lifestyle_score)}`}>
                    {latestPrediction.lifestyle_score}/100
                  </span>
                </div>
              </div>
            </div>
          ) : (
            <div className="h-64 flex items-center justify-center text-gray-500">
              <div className="text-center">
                <Activity className="w-12 h-12 mx-auto mb-4 text-gray-300" />
                <p>No predictions available</p>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Health Risks and Weather */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
        {/* Health Risks */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Health Risk Assessment</h3>
          {latestPrediction?.risks ? (
            <div className="space-y-3">
              {Object.entries(latestPrediction.risks).map(([condition, risk]) => (
                <div key={condition} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <span className="font-medium text-gray-700 capitalize">
                    {condition.replace('_', ' ')}
                  </span>
                  <span className={`px-3 py-1 rounded-full text-sm font-medium ${getRiskColor(risk)}`}>
                    {risk}
                  </span>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center text-gray-500 py-8">
              <AlertTriangle className="w-12 h-12 mx-auto mb-4 text-gray-300" />
              <p>No risk assessment available</p>
            </div>
          )}
        </div>

        {/* Weather Health Risks */}
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-gray-900">Weather Health Risks</h3>
            <button
              onClick={() => fetchDashboardData()}
              className="p-2 text-gray-400 hover:text-blue-500 transition-colors"
              title="Refresh weather data"
            >
              <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
              </svg>
            </button>
          </div>
          {weatherRisks?.health_analysis ? (
            <div className="space-y-4">
              {/* Location */}
              <div className="flex items-center justify-between mb-4">
                <div className="flex items-center space-x-2">
                  <MapPin className="w-4 h-4 text-gray-500" />
                  <span className="text-sm text-gray-600">
                    {weatherRisks.weather_data?.location?.name || 'Current Location'}, {weatherRisks.weather_data?.location?.country || ''}
                  </span>
                </div>
                {weatherRisks.weather_data?.timestamp && (
                  <span className="text-xs text-gray-400">
                    Updated: {new Date(weatherRisks.weather_data.timestamp * 1000).toLocaleTimeString()}
                  </span>
                )}
              </div>

              {/* Current Weather Parameters */}
              {weatherRisks.weather_data?.current_weather && (
                <div className="mb-4 p-4 bg-blue-50 rounded-lg">
                  <h4 className="text-sm font-semibold text-blue-800 mb-3">Current Weather</h4>
                  <div className="grid grid-cols-2 gap-3 text-xs">
                    <div className="flex justify-between">
                      <span className="text-gray-600">Temperature:</span>
                      <span className="font-medium">{weatherRisks.weather_data.current_weather.temperature?.current}°C</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">Feels like:</span>
                      <span className="font-medium">{weatherRisks.weather_data.current_weather.temperature?.feels_like}°C</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">Humidity:</span>
                      <span className="font-medium">{weatherRisks.weather_data.current_weather.humidity?.value}%</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">Pressure:</span>
                      <span className="font-medium">{weatherRisks.weather_data.current_weather.pressure?.value} hPa</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">Wind:</span>
                      <span className="font-medium">{weatherRisks.weather_data.wind?.speed?.value} m/s {weatherRisks.weather_data.wind?.direction?.direction}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">Visibility:</span>
                      <span className="font-medium">{weatherRisks.weather_data.current_weather.visibility?.value} km</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">Clouds:</span>
                      <span className="font-medium">{weatherRisks.weather_data.clouds?.coverage}%</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">UV Index:</span>
                      <span className="font-medium">{weatherRisks.weather_data.current_weather.uv_index || 'N/A'}</span>
                    </div>
                  </div>
                  <div className="mt-2 text-center">
                    <span className="text-sm text-blue-700 capitalize">
                      {weatherRisks.weather_data.current_weather.condition?.description}
                    </span>
                  </div>
                </div>
              )}
              
              {/* Health Risks */}
              {weatherRisks.health_analysis.risks?.length > 0 ? (
                <div className="space-y-2">
                  <h4 className="text-sm font-semibold text-gray-700 mb-2">Health Risks</h4>
                  {weatherRisks.health_analysis.risks.slice(0, 3).map((risk, index) => (
                    <div key={index} className="p-3 bg-yellow-50 border border-yellow-200 rounded-lg">
                      <div className="flex items-start space-x-2">
                        <AlertTriangle className="w-4 h-4 text-yellow-600 mt-0.5 flex-shrink-0" />
                        <div>
                          <p className="text-sm font-medium text-yellow-800 capitalize">{risk.type}</p>
                          <p className="text-xs text-yellow-700">{risk.message}</p>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="text-center text-gray-500 py-4">
                  <CheckCircle className="w-8 h-8 mx-auto mb-2 text-green-500" />
                  <p className="text-sm">No weather-related health risks detected</p>
                </div>
              )}

              {/* Recommendations */}
              {weatherRisks.health_analysis.recommendations?.length > 0 && (
                <div className="mt-4">
                  <h4 className="text-sm font-semibold text-gray-700 mb-2">Recommendations</h4>
                  <ul className="space-y-1">
                    {weatherRisks.health_analysis.recommendations.slice(0, 3).map((rec, index) => (
                      <li key={index} className="text-xs text-gray-600 flex items-start space-x-2">
                        <span className="text-blue-500 mt-1">•</span>
                        <span>{rec}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          ) : (
            <div className="text-center text-gray-500 py-8">
              <Cloud className="w-12 h-12 mx-auto mb-4 text-gray-300" />
              <p>Weather data not available</p>
            </div>
          )}
        </div>
      </div>

      {/* Weather-Based Food Recommendations */}
      <div className="mb-8">
        <FoodRecommendationPanel />
      </div>

      {/* Community Comparison */}
      {communityComparison && (
        <div className="card mb-8">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Community Comparison</h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="text-center">
              <p className="text-2xl font-bold text-health-600">
                {communityComparison.overall?.better_than_percentage || 0}%
              </p>
              <p className="text-sm text-gray-600">Better than overall users</p>
            </div>
            <div className="text-center">
              <p className="text-2xl font-bold text-primary-600">
                {communityComparison.age_group?.better_than_percentage || 0}%
              </p>
              <p className="text-sm text-gray-600">Better than age group</p>
            </div>
            <div className="text-center">
              <p className="text-2xl font-bold text-purple-600">
                {communityComparison.location?.better_than_percentage || 0}%
              </p>
              <p className="text-sm text-gray-600">Better than local users</p>
            </div>
          </div>
        </div>
      )}

      {/* Quick Actions */}
      <div className="card">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Quick Actions</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
          <button
            onClick={generatePrediction}
            disabled={generatingPrediction}
            className="flex items-center space-x-3 p-4 bg-gray-50 hover:bg-gray-100 rounded-lg transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <div className="p-2 bg-orange-100 rounded-lg">
              {generatingPrediction ? (
                <Zap className="w-5 h-5 text-orange-600 animate-pulse" />
              ) : (
                <Brain className="w-5 h-5 text-orange-600" />
              )}
            </div>
            <div>
              <p className="font-medium text-gray-900">
                {generatingPrediction ? 'Generating...' : 'AI Health Prediction'}
              </p>
              <p className="text-sm text-gray-600">Get your health analysis</p>
            </div>
          </button>

          <Link
            to="/profile"
            className="flex items-center space-x-3 p-4 bg-gray-50 hover:bg-gray-100 rounded-lg transition-colors"
          >
            <div className="p-2 bg-primary-100 rounded-lg">
              <Activity className="w-5 h-5 text-primary-600" />
            </div>
            <div>
              <p className="font-medium text-gray-900">Update Profile</p>
              <p className="text-sm text-gray-600">Manage your health data</p>
            </div>
          </Link>

          <Link
            to="/recipes"
            className="flex items-center space-x-3 p-4 bg-gray-50 hover:bg-gray-100 rounded-lg transition-colors"
          >
            <div className="p-2 bg-green-100 rounded-lg">
              <ChefHat className="w-5 h-5 text-green-600" />
            </div>
            <div>
              <p className="font-medium text-gray-900">Generate Recipe</p>
              <p className="text-sm text-gray-600">AI-powered recipes</p>
            </div>
          </Link>

          <Link
            to="/diet-plan"
            className="flex items-center space-x-3 p-4 bg-gray-50 hover:bg-gray-100 rounded-lg transition-colors"
          >
            <div className="p-2 bg-blue-100 rounded-lg">
              <Apple className="w-5 h-5 text-blue-600" />
            </div>
            <div>
              <p className="font-medium text-gray-900">Diet Plan</p>
              <p className="text-sm text-gray-600">Personalized meal plans</p>
            </div>
          </Link>

          <Link
            to="/reports"
            className="flex items-center space-x-3 p-4 bg-gray-50 hover:bg-gray-100 rounded-lg transition-colors"
          >
            <div className="p-2 bg-purple-100 rounded-lg">
              <FileText className="w-5 h-5 text-purple-600" />
            </div>
            <div>
              <p className="font-medium text-gray-900">Health Reports</p>
              <p className="text-sm text-gray-600">Download PDF reports</p>
            </div>
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
