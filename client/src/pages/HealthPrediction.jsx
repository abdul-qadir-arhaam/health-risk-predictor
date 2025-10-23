import React, { useState, useEffect } from 'react';
import api from '../services/api';
import toast from 'react-hot-toast';
import { 
  Brain, 
  Activity, 
  TrendingUp, 
  AlertTriangle, 
  CheckCircle, 
  Clock,
  Zap,
  BarChart3,
  Target,
  Heart,
  Droplets,
  Scale
} from 'lucide-react';

const HealthPrediction = () => {
  const [prediction, setPrediction] = useState(null);
  const [predictionHistory, setPredictionHistory] = useState([]);
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);

  useEffect(() => {
    fetchPredictionData();
  }, []);

  const fetchPredictionData = async () => {
    try {
      setLoading(true);
      const [latestResponse, historyResponse] = await Promise.allSettled([
        api.get('/predict/latest'),
        api.get('/predict/history?per_page=10')
      ]);

      if (latestResponse.status === 'fulfilled') {
        setPrediction(latestResponse.value.data.prediction);
      }

      if (historyResponse.status === 'fulfilled') {
        setPredictionHistory(historyResponse.value.data.predictions);
      }
    } catch (error) {
      console.error('Error fetching prediction data:', error);
      toast.error('Failed to load prediction data');
    } finally {
      setLoading(false);
    }
  };

  const generateNewPrediction = async () => {
    try {
      setGenerating(true);
      const response = await api.post('/predict');
      const newPrediction = response.data.prediction;
      
      setPrediction(newPrediction);
      setPredictionHistory(prev => [newPrediction, ...prev.slice(0, 9)]);
      
      toast.success('Health prediction generated successfully!');
    } catch (error) {
      console.error('Error generating prediction:', error);
      if (error.response?.status === 400) {
        toast.error('Please complete your profile first to generate predictions');
      } else {
        toast.error('Failed to generate prediction');
      }
    } finally {
      setGenerating(false);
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
    if (score >= 80) return 'text-green-600';
    if (score >= 60) return 'text-yellow-600';
    return 'text-red-600';
  };

  const getScoreBgColor = (score) => {
    if (score >= 80) return 'bg-green-50 border-green-200';
    if (score >= 60) return 'bg-yellow-50 border-yellow-200';
    return 'bg-red-50 border-red-200';
  };

  if (loading) {
    return (
      <div className="p-6 pt-20">
        <div className="animate-pulse">
          <div className="h-8 bg-gray-200 rounded w-1/4 mb-6"></div>
          <div className="h-96 bg-gray-200 rounded-lg"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="p-6 pt-20">
      <div className="mb-8">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">Health Risk Prediction</h1>
            <p className="text-gray-600">AI-powered health analysis and risk assessment</p>
          </div>
          <button
            onClick={generateNewPrediction}
            disabled={generating}
            className="btn-primary flex items-center space-x-2"
          >
            {generating ? (
              <Zap className="w-5 h-5 animate-pulse" />
            ) : (
              <Brain className="w-5 h-5" />
            )}
            <span>{generating ? 'Generating...' : 'Generate New Prediction'}</span>
          </button>
        </div>
      </div>

      {!prediction ? (
        <div className="card">
          <div className="text-center py-12">
            <Brain className="w-16 h-16 mx-auto mb-4 text-gray-300" />
            <h3 className="text-xl font-semibold text-gray-900 mb-2">No Predictions Available</h3>
            <p className="text-gray-600 mb-6">
              Generate your first AI health prediction to get personalized insights and risk assessments.
            </p>
            <button
              onClick={generateNewPrediction}
              disabled={generating}
              className="btn-primary flex items-center space-x-2 mx-auto"
            >
              {generating ? (
                <Zap className="w-5 h-5 animate-pulse" />
              ) : (
                <Brain className="w-5 h-5" />
              )}
              <span>{generating ? 'Generating...' : 'Generate Prediction'}</span>
            </button>
          </div>
        </div>
      ) : (
        <>
          {/* Current Prediction Overview */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            <div className="card">
              <div className="flex items-center">
                <div className="p-3 bg-green-100 rounded-lg">
                  <Activity className="w-6 h-6 text-green-600" />
                </div>
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-600">Health Score</p>
                  <p className={`text-2xl font-bold ${getScoreColor(prediction.health_score)}`}>
                    {prediction.health_score}/100
                  </p>
                </div>
              </div>
            </div>

            <div className="card">
              <div className="flex items-center">
                <div className="p-3 bg-blue-100 rounded-lg">
                  <TrendingUp className="w-6 h-6 text-blue-600" />
                </div>
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-600">Lifestyle Score</p>
                  <p className={`text-2xl font-bold ${getScoreColor(prediction.lifestyle_score)}`}>
                    {prediction.lifestyle_score}/100
                  </p>
                </div>
              </div>
            </div>

            <div className="card">
              <div className="flex items-center">
                <div className="p-3 bg-purple-100 rounded-lg">
                  <BarChart3 className="w-6 h-6 text-purple-600" />
                </div>
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-600">AI Confidence</p>
                  <p className="text-2xl font-bold text-purple-600">
                    {Math.round(prediction.confidence * 100)}%
                  </p>
                </div>
              </div>
            </div>

            <div className="card">
              <div className="flex items-center">
                <div className="p-3 bg-orange-100 rounded-lg">
                  <Clock className="w-6 h-6 text-orange-600" />
                </div>
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-600">Generated</p>
                  <p className="text-sm font-bold text-orange-600">
                    {new Date(prediction.prediction_date).toLocaleDateString()}
                  </p>
                </div>
              </div>
            </div>
          </div>

          {/* Risk Assessment */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
            <div className="card">
              <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
                <AlertTriangle className="w-5 h-5 mr-2 text-orange-600" />
                Health Risk Assessment
              </h3>
              <div className="space-y-4">
                {Object.entries(prediction.risks).map(([condition, risk]) => (
                  <div key={condition} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                    <div className="flex items-center space-x-3">
                      {condition === 'heart' && <Heart className="w-5 h-5 text-red-500" />}
                      {condition === 'diabetes' && <Droplets className="w-5 h-5 text-blue-500" />}
                      {condition === 'obesity' && <Scale className="w-5 h-5 text-green-500" />}
                      <span className="font-medium text-gray-700 capitalize">
                        {condition.replace('_', ' ')}
                      </span>
                    </div>
                    <span className={`px-3 py-1 rounded-full text-sm font-medium ${getRiskColor(risk)}`}>
                      {risk}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            <div className="card">
              <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
                <Target className="w-5 h-5 mr-2 text-blue-600" />
                Risk Percentages
              </h3>
              <div className="space-y-4">
                {prediction.heart_disease_percentage && (
                  <div className="space-y-2">
                    <div className="flex justify-between items-center">
                      <span className="text-sm font-medium text-gray-600">Heart Disease Risk</span>
                      <span className="text-sm font-bold text-red-600">
                        {prediction.heart_disease_percentage.toFixed(1)}%
                      </span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div 
                        className="bg-red-500 h-2 rounded-full" 
                        style={{ width: `${prediction.heart_disease_percentage}%` }}
                      ></div>
                    </div>
                  </div>
                )}

                {prediction.diabetes_percentage && (
                  <div className="space-y-2">
                    <div className="flex justify-between items-center">
                      <span className="text-sm font-medium text-gray-600">Diabetes Risk</span>
                      <span className="text-sm font-bold text-blue-600">
                        {prediction.diabetes_percentage.toFixed(1)}%
                      </span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div 
                        className="bg-blue-500 h-2 rounded-full" 
                        style={{ width: `${prediction.diabetes_percentage}%` }}
                      ></div>
                    </div>
                  </div>
                )}

                {prediction.obesity_percentage && (
                  <div className="space-y-2">
                    <div className="flex justify-between items-center">
                      <span className="text-sm font-medium text-gray-600">Obesity Risk</span>
                      <span className="text-sm font-bold text-green-600">
                        {prediction.obesity_percentage.toFixed(1)}%
                      </span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div 
                        className="bg-green-500 h-2 rounded-full" 
                        style={{ width: `${prediction.obesity_percentage}%` }}
                      ></div>
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>

          {/* AI Recommendations */}
          <div className="card mb-8">
            <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
              <Brain className="w-5 h-5 mr-2 text-purple-600" />
              AI Health Recommendations
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {prediction.tips.map((tip, index) => (
                <div key={index} className="flex items-start space-x-3 p-4 bg-green-50 border border-green-200 rounded-lg">
                  <CheckCircle className="w-5 h-5 text-green-600 mt-0.5 flex-shrink-0" />
                  <p className="text-sm text-green-800">{tip}</p>
                </div>
              ))}
            </div>
          </div>

          {/* Prediction History */}
          {predictionHistory.length > 1 && (
            <div className="card">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Prediction History</h3>
              <div className="overflow-x-auto">
                <table className="min-w-full divide-y divide-gray-200">
                  <thead className="bg-gray-50">
                    <tr>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Date
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Health Score
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Lifestyle Score
                      </th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Confidence
                      </th>
                    </tr>
                  </thead>
                  <tbody className="bg-white divide-y divide-gray-200">
                    {predictionHistory.slice(0, 10).map((histPrediction, index) => (
                      <tr key={histPrediction.id} className={index === 0 ? 'bg-green-50' : ''}>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {new Date(histPrediction.prediction_date).toLocaleDateString()}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap">
                          <span className={`text-sm font-medium ${getScoreColor(histPrediction.health_score)}`}>
                            {histPrediction.health_score}/100
                          </span>
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap">
                          <span className={`text-sm font-medium ${getScoreColor(histPrediction.lifestyle_score)}`}>
                            {histPrediction.lifestyle_score}/100
                          </span>
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                          {Math.round(histPrediction.confidence * 100)}%
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}
        </>
      )}
    </div>
  );
};

export default HealthPrediction;
