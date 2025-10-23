import React, { useState, useEffect } from 'react';
import api from '../services/api';
import toast from 'react-hot-toast';
import { 
  Apple, 
  AlertTriangle, 
  CheckCircle, 
  Droplets, 
  Clock, 
  Zap,
  RefreshCw,
  Thermometer,
  Wind,
  Cloud
} from 'lucide-react';

const FoodRecommendationPanel = () => {
  const [foodRecommendations, setFoodRecommendations] = useState(null);
  const [weatherData, setWeatherData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  useEffect(() => {
    fetchFoodRecommendations();
  }, []);

  const fetchFoodRecommendations = async () => {
    try {
      setLoading(true);
      const response = await api.get('/food-recommendations');
      setFoodRecommendations(response.data.food_recommendations);
      setWeatherData(response.data.weather_data);
    } catch (error) {
      console.error('Error fetching food recommendations:', error);
      toast.error('Failed to load food recommendations');
    } finally {
      setLoading(false);
    }
  };

  const refreshRecommendations = async () => {
    try {
      setRefreshing(true);
      await fetchFoodRecommendations();
      toast.success('Food recommendations updated!');
    } catch (error) {
      console.error('Error refreshing recommendations:', error);
      toast.error('Failed to refresh recommendations');
    } finally {
      setRefreshing(false);
    }
  };

  const getTemperatureColor = (category) => {
    switch (category?.toLowerCase()) {
      case 'cold': return 'text-blue-600 bg-blue-50 border-blue-200';
      case 'moderate': return 'text-green-600 bg-green-50 border-green-200';
      case 'hot': return 'text-orange-600 bg-orange-50 border-orange-200';
      case 'extreme': return 'text-red-600 bg-red-50 border-red-200';
      default: return 'text-gray-600 bg-gray-50 border-gray-200';
    }
  };

  const getHumidityColor = (category) => {
    switch (category?.toLowerCase()) {
      case 'low': return 'text-yellow-600 bg-yellow-50 border-yellow-200';
      case 'moderate': return 'text-green-600 bg-green-50 border-green-200';
      case 'high': return 'text-blue-600 bg-blue-50 border-blue-200';
      default: return 'text-gray-600 bg-gray-50 border-gray-200';
    }
  };

  if (loading) {
    return (
      <div className="card">
        <div className="animate-pulse">
          <div className="h-6 bg-gray-200 rounded w-1/3 mb-4"></div>
          <div className="space-y-3">
            <div className="h-4 bg-gray-200 rounded w-full"></div>
            <div className="h-4 bg-gray-200 rounded w-3/4"></div>
            <div className="h-4 bg-gray-200 rounded w-1/2"></div>
          </div>
        </div>
      </div>
    );
  }

  if (!foodRecommendations) {
    return (
      <div className="card">
        <div className="text-center text-gray-500 py-8">
          <Apple className="w-12 h-12 mx-auto mb-4 text-gray-300" />
          <p>Food recommendations not available</p>
        </div>
      </div>
    );
  }

  const { weather_context, foods_to_consume, foods_to_avoid, hydration_recommendations, meal_timing, nutrient_focus, general_recommendations } = foodRecommendations;

  return (
    <div className="card">
      <div className="flex items-center justify-between mb-6">
        <h3 className="text-lg font-semibold text-gray-900 flex items-center">
          <Apple className="w-5 h-5 mr-2 text-green-600" />
          Weather-Based Food Recommendations
        </h3>
        <button
          onClick={refreshRecommendations}
          disabled={refreshing}
          className="p-2 text-gray-400 hover:text-green-500 transition-colors disabled:opacity-50"
          title="Refresh recommendations"
        >
          <RefreshCw className={`w-4 h-4 ${refreshing ? 'animate-spin' : ''}`} />
        </button>
      </div>

      {/* Weather Context */}
      {weatherData && (
        <div className="mb-6 p-4 bg-blue-50 rounded-lg">
          <div className="flex items-center justify-between mb-3">
            <h4 className="text-sm font-semibold text-blue-800 flex items-center">
              <Cloud className="w-4 h-4 mr-1" />
              Current Weather Context
            </h4>
            <div className="text-xs text-blue-600">
              {weatherData.location} • {weatherData.temperature}°C
            </div>
          </div>
          <div className="grid grid-cols-2 gap-3 text-xs">
            <div className="flex items-center space-x-2">
              <Thermometer className="w-3 h-3 text-blue-600" />
              <span className="text-gray-600">Temperature:</span>
              <span className={`px-2 py-1 rounded-full text-xs font-medium ${getTemperatureColor(weather_context?.temperature_category)}`}>
                {weather_context?.temperature_category || 'Unknown'}
              </span>
            </div>
            <div className="flex items-center space-x-2">
              <Droplets className="w-3 h-3 text-blue-600" />
              <span className="text-gray-600">Humidity:</span>
              <span className={`px-2 py-1 rounded-full text-xs font-medium ${getHumidityColor(weather_context?.humidity_category)}`}>
                {weather_context?.humidity_category || 'Unknown'}
              </span>
            </div>
            <div className="flex items-center space-x-2">
              <Wind className="w-3 h-3 text-blue-600" />
              <span className="text-gray-600">Climate:</span>
              <span className="text-blue-700 font-medium">{weather_context?.climate_zone || 'Unknown'}</span>
            </div>
            <div className="flex items-center space-x-2">
              <Zap className="w-3 h-3 text-blue-600" />
              <span className="text-gray-600">Condition:</span>
              <span className="text-blue-700 font-medium">{weatherData.condition}</span>
            </div>
          </div>
        </div>
      )}

      {/* Foods to Consume */}
      {foods_to_consume && foods_to_consume.length > 0 && (
        <div className="mb-6">
          <h4 className="text-sm font-semibold text-gray-700 mb-3 flex items-center">
            <CheckCircle className="w-4 h-4 mr-1 text-green-600" />
            Foods to Consume
          </h4>
          <div className="space-y-3">
            {foods_to_consume.map((category, index) => (
              <div key={index} className="p-3 bg-green-50 border border-green-200 rounded-lg">
                <div className="flex items-center justify-between mb-2">
                  <h5 className="text-sm font-medium text-green-800">{category.category}</h5>
                </div>
                <div className="flex flex-wrap gap-1 mb-2">
                  {category.foods.map((food, foodIndex) => (
                    <span key={foodIndex} className="px-2 py-1 bg-green-100 text-green-700 text-xs rounded-full">
                      {food}
                    </span>
                  ))}
                </div>
                <p className="text-xs text-green-700 mb-1">
                  <strong>Benefits:</strong> {category.benefits}
                </p>
                <p className="text-xs text-green-600">
                  <strong>Suggestions:</strong> {category.serving_suggestions}
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Foods to Avoid */}
      {foods_to_avoid && foods_to_avoid.length > 0 && (
        <div className="mb-6">
          <h4 className="text-sm font-semibold text-gray-700 mb-3 flex items-center">
            <AlertTriangle className="w-4 h-4 mr-1 text-red-600" />
            Foods to Avoid
          </h4>
          <div className="space-y-3">
            {foods_to_avoid.map((category, index) => (
              <div key={index} className="p-3 bg-red-50 border border-red-200 rounded-lg">
                <div className="flex items-center justify-between mb-2">
                  <h5 className="text-sm font-medium text-red-800">{category.category}</h5>
                </div>
                <div className="flex flex-wrap gap-1 mb-2">
                  {category.foods.map((food, foodIndex) => (
                    <span key={foodIndex} className="px-2 py-1 bg-red-100 text-red-700 text-xs rounded-full">
                      {food}
                    </span>
                  ))}
                </div>
                <p className="text-xs text-red-700 mb-1">
                  <strong>Reasons:</strong> {category.reasons}
                </p>
                <p className="text-xs text-red-600">
                  <strong>Alternatives:</strong> {category.alternatives?.join(', ')}
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Hydration Recommendations */}
      {hydration_recommendations && (
        <div className="mb-6">
          <h4 className="text-sm font-semibold text-gray-700 mb-3 flex items-center">
            <Droplets className="w-4 h-4 mr-1 text-blue-600" />
            Hydration Recommendations
          </h4>
          <div className="p-3 bg-blue-50 border border-blue-200 rounded-lg">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
              <div>
                <span className="text-gray-600">Daily Intake:</span>
                <span className="ml-2 font-medium text-blue-700">{hydration_recommendations.daily_intake}</span>
              </div>
              <div>
                <span className="text-gray-600">Timing:</span>
                <span className="ml-2 font-medium text-blue-700">{hydration_recommendations.timing}</span>
              </div>
              <div className="md:col-span-2">
                <span className="text-gray-600">Beverages:</span>
                <div className="flex flex-wrap gap-1 mt-1">
                  {hydration_recommendations.beverages?.map((beverage, index) => (
                    <span key={index} className="px-2 py-1 bg-blue-100 text-blue-700 text-xs rounded-full">
                      {beverage}
                    </span>
                  ))}
                </div>
              </div>
              {hydration_recommendations.special_considerations && (
                <div className="md:col-span-2">
                  <span className="text-gray-600">Special Notes:</span>
                  <span className="ml-2 text-blue-700">{hydration_recommendations.special_considerations}</span>
                </div>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Meal Timing */}
      {meal_timing && (
        <div className="mb-6">
          <h4 className="text-sm font-semibold text-gray-700 mb-3 flex items-center">
            <Clock className="w-4 h-4 mr-1 text-purple-600" />
            Meal Timing Recommendations
          </h4>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
            {Object.entries(meal_timing).map(([meal, recommendation]) => (
              <div key={meal} className="p-3 bg-purple-50 border border-purple-200 rounded-lg">
                <div className="font-medium text-purple-800 capitalize mb-1">{meal}</div>
                <div className="text-purple-700">{recommendation}</div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Nutrient Focus */}
      {nutrient_focus && (
        <div className="mb-6">
          <h4 className="text-sm font-semibold text-gray-700 mb-3 flex items-center">
            <Zap className="w-4 h-4 mr-1 text-yellow-600" />
            Nutrient Focus
          </h4>
          <div className="p-3 bg-yellow-50 border border-yellow-200 rounded-lg">
            <div className="mb-2">
              <span className="text-gray-600 text-xs">Primary Nutrients:</span>
              <div className="flex flex-wrap gap-1 mt-1">
                {nutrient_focus.primary_nutrients?.map((nutrient, index) => (
                  <span key={index} className="px-2 py-1 bg-yellow-100 text-yellow-700 text-xs rounded-full">
                    {nutrient}
                  </span>
                ))}
              </div>
            </div>
            {nutrient_focus.supplements && nutrient_focus.supplements.length > 0 && (
              <div className="mb-2">
                <span className="text-gray-600 text-xs">Supplements:</span>
                <div className="flex flex-wrap gap-1 mt-1">
                  {nutrient_focus.supplements.map((supplement, index) => (
                    <span key={index} className="px-2 py-1 bg-yellow-100 text-yellow-700 text-xs rounded-full">
                      {supplement}
                    </span>
                  ))}
                </div>
              </div>
            )}
            <p className="text-xs text-yellow-700 mt-2">
              <strong>Reasoning:</strong> {nutrient_focus.reasoning}
            </p>
          </div>
        </div>
      )}

      {/* General Recommendations */}
      {general_recommendations && general_recommendations.length > 0 && (
        <div>
          <h4 className="text-sm font-semibold text-gray-700 mb-3 flex items-center">
            <CheckCircle className="w-4 h-4 mr-1 text-gray-600" />
            General Recommendations
          </h4>
          <ul className="space-y-1">
            {general_recommendations.map((recommendation, index) => (
              <li key={index} className="text-xs text-gray-600 flex items-start space-x-2">
                <span className="text-green-500 mt-1">•</span>
                <span>{recommendation}</span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default FoodRecommendationPanel;
