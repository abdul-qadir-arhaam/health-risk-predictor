import React, { useState, useEffect, useRef } from 'react';
import api from '../services/api';
import { MapPin, Search, X } from 'lucide-react';

const CitySelector = ({ value, onChange, placeholder = "Search for a city..." }) => {
  const [query, setQuery] = useState('');
  const [cities, setCities] = useState([]);
  const [isOpen, setIsOpen] = useState(false);
  const [loading, setLoading] = useState(false);
  const [selectedCity, setSelectedCity] = useState(null);
  const inputRef = useRef(null);
  const dropdownRef = useRef(null);

  // Debounce search
  useEffect(() => {
    const timeoutId = setTimeout(() => {
      if (query.length >= 2) {
        searchCities(query);
      } else {
        setCities([]);
        setIsOpen(false);
      }
    }, 300);

    return () => clearTimeout(timeoutId);
  }, [query]);

  // Handle clicks outside to close dropdown
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target) && 
          inputRef.current && !inputRef.current.contains(event.target)) {
        setIsOpen(false);
      }
    };

    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const searchCities = async (searchQuery) => {
    try {
      setLoading(true);
      const response = await api.get(`/weather/cities?q=${encodeURIComponent(searchQuery)}&limit=10`);
      setCities(response.data.cities || []);
      setIsOpen(true);
    } catch (error) {
      console.error('Error searching cities:', error);
      setCities([]);
    } finally {
      setLoading(false);
    }
  };

  const handleCitySelect = (city) => {
    setSelectedCity(city);
    setQuery(city.display_name);
    setIsOpen(false);
    
    // Call the onChange function with the selected city data
    onChange({
      city: city.name,
      country: city.country,
      state: city.state,
      latitude: city.lat,
      longitude: city.lon
    });
  };

  const handleInputChange = (e) => {
    const value = e.target.value;
    setQuery(value);
    
    // If user clears the input, clear selection
    if (!value) {
      setSelectedCity(null);
      onChange({
        city: '',
        country: '',
        state: '',
        latitude: '',
        longitude: ''
      });
    }
  };

  const handleClear = () => {
    setQuery('');
    setSelectedCity(null);
    setCities([]);
    setIsOpen(false);
    onChange({
      city: '',
      country: '',
      state: '',
      latitude: '',
      longitude: ''
    });
    inputRef.current?.focus();
  };

  // Initialize with existing value
  useEffect(() => {
    if (value && value.city && value.country) {
      setQuery(`${value.city}, ${value.state ? value.state + ', ' : ''}${value.country}`);
      setSelectedCity({
        name: value.city,
        country: value.country,
        state: value.state || '',
        lat: value.latitude || 0,
        lon: value.longitude || 0,
        display_name: `${value.city}, ${value.state ? value.state + ', ' : ''}${value.country}`
      });
    }
  }, [value]);

  return (
    <div className="relative">
      <div className="relative">
        <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
          <Search className="h-4 w-4 text-gray-400" />
        </div>
        <input
          ref={inputRef}
          type="text"
          value={query}
          onChange={handleInputChange}
          onFocus={() => {
            if (cities.length > 0) {
              setIsOpen(true);
            }
          }}
          className="input-field pl-10 pr-10"
          placeholder={placeholder}
          autoComplete="off"
        />
        {query && (
          <button
            type="button"
            onClick={handleClear}
            className="absolute inset-y-0 right-0 pr-3 flex items-center text-gray-400 hover:text-gray-600"
          >
            <X className="h-4 w-4" />
          </button>
        )}
      </div>

      {/* Dropdown */}
      {isOpen && (
        <div
          ref={dropdownRef}
          className="absolute z-50 w-full mt-1 bg-white border border-gray-300 rounded-md shadow-lg max-h-60 overflow-auto"
        >
          {loading ? (
            <div className="px-4 py-3 text-sm text-gray-500 flex items-center">
              <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-blue-500 mr-2"></div>
              Searching cities...
            </div>
          ) : cities.length > 0 ? (
            <div className="py-1">
              {cities.map((city, index) => (
                <button
                  key={index}
                  type="button"
                  onClick={() => handleCitySelect(city)}
                  className="w-full px-4 py-2 text-left text-sm hover:bg-gray-100 focus:bg-gray-100 focus:outline-none flex items-start space-x-2"
                >
                  <MapPin className="h-4 w-4 text-gray-400 mt-0.5 flex-shrink-0" />
                  <div>
                    <div className="font-medium text-gray-900">{city.name}</div>
                    <div className="text-gray-500 text-xs">
                      {city.state && `${city.state}, `}{city.country}
                    </div>
                  </div>
                </button>
              ))}
            </div>
          ) : query.length >= 2 ? (
            <div className="px-4 py-3 text-sm text-gray-500">
              No cities found for "{query}"
            </div>
          ) : null}
        </div>
      )}
    </div>
  );
};

export default CitySelector;

