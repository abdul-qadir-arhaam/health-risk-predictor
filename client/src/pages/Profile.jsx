import React, { useState, useEffect } from 'react';
import api from '../services/api';
import toast from 'react-hot-toast';
import CitySelector from '../components/CitySelector';
import { 
  User, 
  Calendar, 
  Weight, 
  Ruler, 
  Activity, 
  Utensils, 
  Moon, 
  Cigarette, 
  Wine, 
  MapPin,
  Save,
  Plus,
  TestTube
} from 'lucide-react';

const Profile = () => {
  const [activeTab, setActiveTab] = useState('profile');
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [profileData, setProfileData] = useState({
    user: null,
    profile: null,
    latest_lab_results: null
  });
  const [formData, setFormData] = useState({
    gender: '',
    date_of_birth: '',
    weight: '',
    height: '',
    activity_level: '',
    diet_type: '',
    sleep_pattern: '',
    smoking_habit: '',
    drinking_habit: '',
    city: '',
    country: '',
    state: '',
    latitude: '',
    longitude: ''
  });
  const [selectedCity, setSelectedCity] = useState({
    city: '',
    country: '',
    state: '',
    latitude: '',
    longitude: ''
  });
  const [labData, setLabData] = useState({
    cholesterol: '',
    hdl_cholesterol: '',
    ldl_cholesterol: '',
    glucose: '',
    hba1c: '',
    oxygen_level: '',
    systolic_bp: '',
    diastolic_bp: '',
    heart_rate: '',
    body_fat_percentage: '',
    muscle_mass: '',
    bone_density: '',
    stress_level: '',
    energy_level: '',
    sleep_quality: '',
    sleep_duration: '',
    notes: ''
  });

  useEffect(() => {
    fetchProfileData();
  }, []);

  const fetchProfileData = async () => {
    try {
      setLoading(true);
      const response = await api.get('/profile');
      const data = response.data;
      
      setProfileData(data);
      
      // Populate form with existing data
      if (data.profile) {
        setFormData({
          gender: data.profile.gender || '',
          date_of_birth: data.profile.date_of_birth || '',
          weight: data.profile.weight || '',
          height: data.profile.height || '',
          activity_level: data.profile.activity_level || '',
          diet_type: data.profile.diet_type || '',
          sleep_pattern: data.profile.sleep_pattern || '',
          smoking_habit: data.profile.smoking_habit || '',
          drinking_habit: data.profile.drinking_habit || '',
          city: data.profile.city || '',
          country: data.profile.country || '',
          state: data.profile.state || '',
          latitude: data.profile.latitude || '',
          longitude: data.profile.longitude || ''
        });

        // Set selected city for the city selector
        if (data.profile.city && data.profile.country) {
          setSelectedCity({
            city: data.profile.city || '',
            country: data.profile.country || '',
            state: data.profile.state || '',
            latitude: data.profile.latitude || '',
            longitude: data.profile.longitude || ''
          });
        }
      }
      
      // Populate lab data
      if (data.latest_lab_results) {
        setLabData({
          cholesterol: data.latest_lab_results.cholesterol || '',
          hdl_cholesterol: data.latest_lab_results.hdl_cholesterol || '',
          ldl_cholesterol: data.latest_lab_results.ldl_cholesterol || '',
          glucose: data.latest_lab_results.glucose || '',
          hba1c: data.latest_lab_results.hba1c || '',
          oxygen_level: data.latest_lab_results.oxygen_level || '',
          systolic_bp: data.latest_lab_results.systolic_bp || '',
          diastolic_bp: data.latest_lab_results.diastolic_bp || '',
          heart_rate: data.latest_lab_results.heart_rate || '',
          body_fat_percentage: data.latest_lab_results.body_fat_percentage || '',
          muscle_mass: data.latest_lab_results.muscle_mass || '',
          bone_density: data.latest_lab_results.bone_density || '',
          stress_level: data.latest_lab_results.stress_level || '',
          energy_level: data.latest_lab_results.energy_level || '',
          sleep_quality: data.latest_lab_results.sleep_quality || '',
          sleep_duration: data.latest_lab_results.sleep_duration || '',
          notes: data.latest_lab_results.notes || ''
        });
      }
    } catch (error) {
      console.error('Error fetching profile:', error);
      toast.error('Failed to load profile data');
    } finally {
      setLoading(false);
    }
  };

  const handleProfileChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleCitySelect = (cityData) => {
    setSelectedCity(cityData);
    setFormData(prev => ({
      ...prev,
      city: cityData.city,
      country: cityData.country,
      state: cityData.state,
      latitude: cityData.latitude,
      longitude: cityData.longitude
    }));
  };

  const handleLabChange = (e) => {
    setLabData({
      ...labData,
      [e.target.name]: e.target.value
    });
  };

  const handleProfileSubmit = async (e) => {
    e.preventDefault();
    setSaving(true);
    
    try {
      await api.put('/profile', formData);
      toast.success('Profile updated successfully!');
      fetchProfileData();
    } catch (error) {
      console.error('Error updating profile:', error);
      toast.error('Failed to update profile');
    } finally {
      setSaving(false);
    }
  };

  const handleLabSubmit = async (e) => {
    e.preventDefault();
    setSaving(true);
    
    try {
      await api.post('/profile/labs', labData);
      toast.success('Lab results added successfully!');
      fetchProfileData();
    } catch (error) {
      console.error('Error adding lab results:', error);
      toast.error('Failed to add lab results');
    } finally {
      setSaving(false);
    }
  };

  const getCurrentLocation = async () => {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition(
        async (position) => {
          const lat = position.coords.latitude;
          const lon = position.coords.longitude;
          
          try {
            // Get city name using reverse geocoding
            const response = await api.get(`/weather/cities?lat=${lat}&lon=${lon}&limit=1`);
            const cities = response.data.cities;
            
            if (cities && cities.length > 0) {
              const city = cities[0];
              setSelectedCity({
                city: city.name,
                country: city.country,
                state: city.state,
                latitude: city.lat,
                longitude: city.lon
              });
              setFormData(prev => ({
                ...prev,
                city: city.name,
                country: city.country,
                state: city.state,
                latitude: city.lat.toString(),
                longitude: city.lon.toString()
              }));
              toast.success(`Location detected: ${city.name}, ${city.country}`);
            } else {
              // Fallback to coordinates only
              setFormData(prev => ({
                ...prev,
                latitude: lat.toString(),
                longitude: lon.toString()
              }));
              toast.success('Location detected (coordinates only)');
            }
          } catch (error) {
            console.error('Error getting city name:', error);
            // Fallback to coordinates only
            setFormData(prev => ({
              ...prev,
              latitude: lat.toString(),
              longitude: lon.toString()
            }));
            toast.success('Location detected (coordinates only)');
          }
        },
        (error) => {
          console.error('Geolocation error:', error);
          let errorMessage = 'Failed to get location';
          
          switch(error.code) {
            case error.PERMISSION_DENIED:
              errorMessage = 'Location access denied by user';
              break;
            case error.POSITION_UNAVAILABLE:
              errorMessage = 'Location information unavailable';
              break;
            case error.TIMEOUT:
              errorMessage = 'Location request timed out';
              break;
            default:
              errorMessage = 'Unknown location error';
              break;
          }
          
          toast.error(errorMessage);
        },
        {
          enableHighAccuracy: true,
          timeout: 10000,
          maximumAge: 300000 // 5 minutes
        }
      );
    } else {
      toast.error('Geolocation is not supported by this browser');
    }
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

  const { user, profile } = profileData;

  return (
    <div className="p-6 pt-20">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Profile</h1>
        <p className="text-gray-600">Manage your personal information and health data.</p>
      </div>

      {/* Tabs */}
      <div className="mb-6">
        <div className="border-b border-gray-200">
          <nav className="-mb-px flex space-x-8">
            <button
              onClick={() => setActiveTab('profile')}
              className={`py-2 px-1 border-b-2 font-medium text-sm ${
                activeTab === 'profile'
                  ? 'border-primary-500 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              Personal Information
            </button>
            <button
              onClick={() => setActiveTab('labs')}
              className={`py-2 px-1 border-b-2 font-medium text-sm ${
                activeTab === 'labs'
                  ? 'border-primary-500 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              Lab Results
            </button>
          </nav>
        </div>
      </div>

      {/* Profile Tab */}
      {activeTab === 'profile' && (
        <div className="card">
          <div className="flex items-center space-x-3 mb-6">
            <div className="p-3 bg-primary-100 rounded-lg">
              <User className="w-6 h-6 text-primary-600" />
            </div>
            <div>
              <h2 className="text-xl font-semibold text-gray-900">Personal Information</h2>
              <p className="text-gray-600">Update your basic health profile</p>
            </div>
          </div>

          <form onSubmit={handleProfileSubmit} className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {/* Basic Information */}
              <div className="space-y-4">
                <h3 className="text-lg font-medium text-gray-900">Basic Information</h3>
                
                <div>
                  <label className="label">Gender</label>
                  <select
                    name="gender"
                    value={formData.gender}
                    onChange={handleProfileChange}
                    className="input-field"
                  >
                    <option value="">Select gender</option>
                    <option value="male">Male</option>
                    <option value="female">Female</option>
                    <option value="other">Other</option>
                  </select>
                </div>

                <div>
                  <label className="label">Date of Birth</label>
                  <input
                    type="date"
                    name="date_of_birth"
                    value={formData.date_of_birth}
                    onChange={handleProfileChange}
                    className="input-field"
                  />
                </div>

                <div>
                  <label className="label">Weight (kg)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="weight"
                    value={formData.weight}
                    onChange={handleProfileChange}
                    className="input-field"
                    placeholder="Enter your weight"
                  />
                </div>

                <div>
                  <label className="label">Height (cm)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="height"
                    value={formData.height}
                    onChange={handleProfileChange}
                    className="input-field"
                    placeholder="Enter your height"
                  />
                </div>
              </div>

              {/* Lifestyle Information */}
              <div className="space-y-4">
                <h3 className="text-lg font-medium text-gray-900">Lifestyle Information</h3>
                
                <div>
                  <label className="label">Activity Level</label>
                  <select
                    name="activity_level"
                    value={formData.activity_level}
                    onChange={handleProfileChange}
                    className="input-field"
                  >
                    <option value="">Select activity level</option>
                    <option value="sedentary">Sedentary</option>
                    <option value="lightly_active">Lightly Active</option>
                    <option value="moderately_active">Moderately Active</option>
                    <option value="very_active">Very Active</option>
                    <option value="extremely_active">Extremely Active</option>
                  </select>
                </div>

                <div>
                  <label className="label">Diet Type</label>
                  <select
                    name="diet_type"
                    value={formData.diet_type}
                    onChange={handleProfileChange}
                    className="input-field"
                  >
                    <option value="">Select diet type</option>
                    <option value="omnivore">Omnivore</option>
                    <option value="vegetarian">Vegetarian</option>
                    <option value="vegan">Vegan</option>
                    <option value="keto">Keto</option>
                    <option value="paleo">Paleo</option>
                    <option value="mediterranean">Mediterranean</option>
                    <option value="other">Other</option>
                  </select>
                </div>

                <div>
                  <label className="label">Sleep Pattern</label>
                  <select
                    name="sleep_pattern"
                    value={formData.sleep_pattern}
                    onChange={handleProfileChange}
                    className="input-field"
                  >
                    <option value="">Select sleep pattern</option>
                    <option value="poor">Poor</option>
                    <option value="fair">Fair</option>
                    <option value="good">Good</option>
                    <option value="excellent">Excellent</option>
                  </select>
                </div>

                <div>
                  <label className="label">Smoking Habit</label>
                  <select
                    name="smoking_habit"
                    value={formData.smoking_habit}
                    onChange={handleProfileChange}
                    className="input-field"
                  >
                    <option value="">Select smoking habit</option>
                    <option value="never">Never</option>
                    <option value="former">Former</option>
                    <option value="current">Current</option>
                  </select>
                </div>

                <div>
                  <label className="label">Drinking Habit</label>
                  <select
                    name="drinking_habit"
                    value={formData.drinking_habit}
                    onChange={handleProfileChange}
                    className="input-field"
                  >
                    <option value="">Select drinking habit</option>
                    <option value="never">Never</option>
                    <option value="occasional">Occasional</option>
                    <option value="moderate">Moderate</option>
                    <option value="heavy">Heavy</option>
                  </select>
                </div>
              </div>
            </div>

            {/* Location */}
            <div className="space-y-4">
              <h3 className="text-lg font-medium text-gray-900">Location</h3>
              <div className="space-y-4">
                <div>
                  <label className="label">Location</label>
                  <CitySelector
                    value={selectedCity}
                    onChange={handleCitySelect}
                    placeholder="Search for your city..."
                  />
                  <p className="text-xs text-gray-500 mt-1">
                    Search for cities with real-time weather data available
                  </p>
                </div>
                
                {/* Display selected city details */}
                {selectedCity.city && (
                  <div className="p-3 bg-blue-50 rounded-lg">
                    <div className="flex items-center space-x-2 text-sm">
                      <MapPin className="h-4 w-4 text-blue-600" />
                      <span className="font-medium text-blue-800">
                        {selectedCity.city}
                        {selectedCity.state && `, ${selectedCity.state}`}
                        {selectedCity.country && `, ${selectedCity.country}`}
                      </span>
                    </div>
                    <div className="text-xs text-blue-600 mt-1">
                      Coordinates: {selectedCity.latitude}, {selectedCity.longitude}
                    </div>
                  </div>
                )}
              </div>
              
              <div className="flex items-center space-x-4">
                <button
                  type="button"
                  onClick={getCurrentLocation}
                  className="btn-secondary flex items-center space-x-2"
                >
                  <MapPin className="w-4 h-4" />
                  <span>Get Current Location</span>
                </button>
              </div>
            </div>

            <div className="flex justify-end">
              <button
                type="submit"
                disabled={saving}
                className="btn-primary flex items-center space-x-2"
              >
                <Save className="w-4 h-4" />
                <span>{saving ? 'Saving...' : 'Save Profile'}</span>
              </button>
            </div>
          </form>
        </div>
      )}

      {/* Lab Results Tab */}
      {activeTab === 'labs' && (
        <div className="card">
          <div className="flex items-center space-x-3 mb-6">
            <div className="p-3 bg-green-100 rounded-lg">
              <TestTube className="w-6 h-6 text-green-600" />
            </div>
            <div>
              <h2 className="text-xl font-semibold text-gray-900">Lab Results</h2>
              <p className="text-gray-600">Add your latest lab test results (optional)</p>
            </div>
          </div>

          <form onSubmit={handleLabSubmit} className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {/* Blood Tests */}
              <div className="space-y-4">
                <h3 className="text-lg font-medium text-gray-900">Blood Tests</h3>
                
                <div>
                  <label className="label">Cholesterol (mg/dL)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="cholesterol"
                    value={labData.cholesterol}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="Total cholesterol"
                  />
                </div>

                <div>
                  <label className="label">HDL Cholesterol (mg/dL)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="hdl_cholesterol"
                    value={labData.hdl_cholesterol}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="HDL cholesterol"
                  />
                </div>

                <div>
                  <label className="label">LDL Cholesterol (mg/dL)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="ldl_cholesterol"
                    value={labData.ldl_cholesterol}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="LDL cholesterol"
                  />
                </div>

                <div>
                  <label className="label">Glucose (mg/dL)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="glucose"
                    value={labData.glucose}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="Blood glucose"
                  />
                </div>

                <div>
                  <label className="label">HbA1c (%)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="hba1c"
                    value={labData.hba1c}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="HbA1c percentage"
                  />
                </div>
              </div>

              {/* Vital Signs */}
              <div className="space-y-4">
                <h3 className="text-lg font-medium text-gray-900">Vital Signs</h3>
                
                <div>
                  <label className="label">Oxygen Level (%)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="oxygen_level"
                    value={labData.oxygen_level}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="Blood oxygen saturation"
                  />
                </div>

                <div>
                  <label className="label">Systolic BP (mmHg)</label>
                  <input
                    type="number"
                    name="systolic_bp"
                    value={labData.systolic_bp}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="Systolic blood pressure"
                  />
                </div>

                <div>
                  <label className="label">Diastolic BP (mmHg)</label>
                  <input
                    type="number"
                    name="diastolic_bp"
                    value={labData.diastolic_bp}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="Diastolic blood pressure"
                  />
                </div>

                <div>
                  <label className="label">Heart Rate (bpm)</label>
                  <input
                    type="number"
                    name="heart_rate"
                    value={labData.heart_rate}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="Resting heart rate"
                  />
                </div>
              </div>

              {/* Body Composition */}
              <div className="space-y-4">
                <h3 className="text-lg font-medium text-gray-900">Body Composition</h3>
                
                <div>
                  <label className="label">Body Fat (%)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="body_fat_percentage"
                    value={labData.body_fat_percentage}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="Body fat percentage"
                  />
                </div>

                <div>
                  <label className="label">Muscle Mass (kg)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="muscle_mass"
                    value={labData.muscle_mass}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="Muscle mass"
                  />
                </div>

                <div>
                  <label className="label">Bone Density</label>
                  <input
                    type="number"
                    step="0.1"
                    name="bone_density"
                    value={labData.bone_density}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="Bone density score"
                  />
                </div>

                <div>
                  <label className="label">Sleep Duration (hours)</label>
                  <input
                    type="number"
                    step="0.1"
                    name="sleep_duration"
                    value={labData.sleep_duration}
                    onChange={handleLabChange}
                    className="input-field"
                    placeholder="Average sleep duration"
                  />
                </div>
              </div>
            </div>

            {/* Additional Information */}
            <div className="space-y-4">
              <h3 className="text-lg font-medium text-gray-900">Additional Information</h3>
              
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div>
                  <label className="label">Stress Level</label>
                  <select
                    name="stress_level"
                    value={labData.stress_level}
                    onChange={handleLabChange}
                    className="input-field"
                  >
                    <option value="">Select stress level</option>
                    <option value="low">Low</option>
                    <option value="moderate">Moderate</option>
                    <option value="high">High</option>
                    <option value="very_high">Very High</option>
                  </select>
                </div>

                <div>
                  <label className="label">Energy Level</label>
                  <select
                    name="energy_level"
                    value={labData.energy_level}
                    onChange={handleLabChange}
                    className="input-field"
                  >
                    <option value="">Select energy level</option>
                    <option value="low">Low</option>
                    <option value="moderate">Moderate</option>
                    <option value="high">High</option>
                    <option value="very_high">Very High</option>
                  </select>
                </div>

                <div>
                  <label className="label">Sleep Quality</label>
                  <select
                    name="sleep_quality"
                    value={labData.sleep_quality}
                    onChange={handleLabChange}
                    className="input-field"
                  >
                    <option value="">Select sleep quality</option>
                    <option value="poor">Poor</option>
                    <option value="fair">Fair</option>
                    <option value="good">Good</option>
                    <option value="excellent">Excellent</option>
                  </select>
                </div>
              </div>

              <div>
                <label className="label">Notes</label>
                <textarea
                  name="notes"
                  value={labData.notes}
                  onChange={handleLabChange}
                  rows={3}
                  className="input-field"
                  placeholder="Additional notes about your health..."
                />
              </div>
            </div>

            <div className="flex justify-end">
              <button
                type="submit"
                disabled={saving}
                className="btn-success flex items-center space-x-2"
              >
                <Plus className="w-4 h-4" />
                <span>{saving ? 'Saving...' : 'Add Lab Results'}</span>
              </button>
            </div>
          </form>
        </div>
      )}
    </div>
  );
};

export default Profile;


