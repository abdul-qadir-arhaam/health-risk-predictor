import React, { useState, useEffect } from 'react';
import api from '../services/api';
import toast from 'react-hot-toast';
import { 
  FileText, 
  Download, 
  Trash2, 
  Calendar,
  Eye,
  Plus,
  Filter,
  Search
} from 'lucide-react';

const Reports = () => {
  const [reports, setReports] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedReport, setSelectedReport] = useState(null);
  const [showModal, setShowModal] = useState(false);
  const [filterType, setFilterType] = useState('all');
  const [predictions, setPredictions] = useState([]);
  const [generatingReport, setGeneratingReport] = useState(false);

  useEffect(() => {
    fetchReports();
    fetchPredictions();
  }, []);

  // Check if user is authenticated
  const isAuthenticated = () => {
    return localStorage.getItem('token') !== null;
  };

  const fetchReports = async () => {
    try {
      setLoading(true);
      const response = await api.get('/reports');
      setReports(response.data.reports);
    } catch (error) {
      console.error('Error fetching reports:', error);
      toast.error('Failed to load reports');
    } finally {
      setLoading(false);
    }
  };

  const fetchPredictions = async () => {
    try {
      console.log('Fetching predictions...');
      const response = await api.get('/predict/history?per_page=10');
      console.log('Predictions response:', response.data);
      setPredictions(response.data.predictions || []);
    } catch (error) {
      console.error('Error fetching predictions:', error);
      console.error('Error details:', error.response?.data);
      toast.error('Failed to load predictions. Please ensure you are logged in and have generated health predictions.');
    }
  };

  const handleGenerateReport = async (predictionId) => {
    try {
      setGeneratingReport(true);
      console.log(`Generating report for prediction ${predictionId}`);
      const response = await api.post(`/reports/${predictionId}`);
      console.log('Report generation response:', response.data);
      
      const newReport = response.data.report;
      setReports(prev => [newReport, ...prev]);
      
      toast.success('Report generated successfully!');
    } catch (error) {
      console.error('Error generating report:', error);
      console.error('Error response:', error.response?.data);
      const errorMessage = error.response?.data?.message || error.message || 'Failed to generate report';
      toast.error(`Failed to generate report: ${errorMessage}`);
    } finally {
      setGeneratingReport(false);
    }
  };

  const handleDownloadReport = async (reportId) => {
    try {
      const response = await api.get(`/reports/${reportId}/download`, {
        responseType: 'blob'
      });
      
      // Create blob link to download
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `health_report_${reportId}.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
      
      toast.success('Report downloaded successfully!');
    } catch (error) {
      console.error('Error downloading report:', error);
      toast.error('Failed to download report');
    }
  };

  const handleSaveReport = (report) => {
    try {
      // Create a comprehensive text report
      const reportText = generateReportText(report);
      
      // Create blob and download
      const blob = new Blob([reportText], { type: 'text/plain' });
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      link.download = `health_report_${report.id}_${new Date().toISOString().split('T')[0]}.txt`;
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
      
      toast.success('Report saved successfully!');
    } catch (error) {
      console.error('Error saving report:', error);
      toast.error('Failed to save report');
    }
  };

  const generateReportText = (report) => {
    const content = report.content;
    let text = '';
    
    text += `COMPREHENSIVE HEALTH REPORT\n`;
    text += `================================\n\n`;
    text += `Report Title: ${report.title}\n`;
    text += `Generated: ${new Date(report.generated_at).toLocaleDateString()}\n`;
    text += `AI Model: ${report.ai_model || 'N/A'}\n\n`;
    
    // Personal Information
    if (content.user_info) {
      text += `PERSONAL INFORMATION\n`;
      text += `-------------------\n`;
      Object.entries(content.user_info).forEach(([key, value]) => {
        text += `${key.replace('_', ' ').toUpperCase()}: ${value || 'N/A'}\n`;
      });
      text += `\n`;
    }
    
    // Lab Results
    if (content.lab_data) {
      text += `LAB RESULTS\n`;
      text += `-----------\n`;
      Object.entries(content.lab_data).forEach(([key, value]) => {
        text += `${key.replace('_', ' ').toUpperCase()}: ${value || 'N/A'}\n`;
      });
      text += `\n`;
    }
    
    // Health Summary
    if (content.health_summary) {
      text += `HEALTH SUMMARY\n`;
      text += `--------------\n`;
      text += `Overall Health Score: ${content.health_summary.overall_health_score}/100\n`;
      text += `Lifestyle Score: ${content.health_summary.lifestyle_score}/100\n\n`;
      
      if (content.health_summary.disease_probabilities) {
        text += `DISEASE PROBABILITIES\n`;
        text += `-------------------\n`;
        Object.entries(content.health_summary.disease_probabilities).forEach(([disease, percentage]) => {
          text += `${disease.replace('_', ' ').toUpperCase()}: ${percentage ? `${percentage.toFixed(1)}%` : 'N/A'}\n`;
        });
        text += `\n`;
      }
      
      if (content.health_summary.ai_recommendations) {
        text += `AI RECOMMENDATIONS\n`;
        text += `------------------\n`;
        content.health_summary.ai_recommendations.forEach((tip, index) => {
          text += `${index + 1}. ${tip}\n`;
        });
        text += `\n`;
      }
      
      if (content.health_summary.confidence_level) {
        text += `AI Confidence Level: ${Math.round(content.health_summary.confidence_level * 100)}%\n\n`;
      }
    }
    
    // Risk Levels
    if (content.prediction_data && content.prediction_data.risks) {
      text += `HEALTH RISKS\n`;
      text += `------------\n`;
      Object.entries(content.prediction_data.risks).forEach(([condition, risk]) => {
        text += `${condition.replace('_', ' ').toUpperCase()}: ${risk.toUpperCase()}\n`;
      });
      text += `\n`;
    }
    
    text += `\n--- End of Report ---\n`;
    text += `Generated by HealthApp AI System\n`;
    
    return text;
  };

  const handleDeleteReport = async (reportId) => {
    if (!window.confirm('Are you sure you want to delete this report?')) {
      return;
    }

    try {
      await api.delete(`/reports/${reportId}`);
      setReports(prev => prev.filter(report => report.id !== reportId));
      toast.success('Report deleted successfully');
    } catch (error) {
      console.error('Error deleting report:', error);
      toast.error('Failed to delete report');
    }
  };

  const handleViewReport = async (reportId) => {
    try {
      const response = await api.get(`/reports/${reportId}`);
      setSelectedReport(response.data.report);
      setShowModal(true);
    } catch (error) {
      console.error('Error fetching report:', error);
      toast.error('Failed to load report details');
    }
  };

  const getReportTypeColor = (type) => {
    switch (type) {
      case 'health_summary': return 'text-blue-600 bg-blue-50 border-blue-200';
      case 'risk_assessment': return 'text-red-600 bg-red-50 border-red-200';
      case 'lifestyle_analysis': return 'text-green-600 bg-green-50 border-green-200';
      case 'weather_impact': return 'text-yellow-600 bg-yellow-50 border-yellow-200';
      case 'community_comparison': return 'text-purple-600 bg-purple-50 border-purple-200';
      default: return 'text-gray-600 bg-gray-50 border-gray-200';
    }
  };

  const formatReportType = (type) => {
    return type.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase());
  };

  const filteredReports = filterType === 'all' 
    ? reports 
    : reports.filter(report => report.report_type === filterType);

  return (
    <div className="p-6 pt-20">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Health Reports</h1>
        <p className="text-gray-600">View and download your health assessment reports.</p>
      </div>

      {/* Filters */}
      <div className="mb-6">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-4">
            <div className="flex items-center space-x-2">
              <Filter className="w-4 h-4 text-gray-500" />
              <select
                value={filterType}
                onChange={(e) => setFilterType(e.target.value)}
                className="input-field w-auto"
              >
                <option value="all">All Reports</option>
                <option value="health_summary">Health Summary</option>
                <option value="risk_assessment">Risk Assessment</option>
                <option value="lifestyle_analysis">Lifestyle Analysis</option>
                <option value="weather_impact">Weather Impact</option>
                <option value="community_comparison">Community Comparison</option>
              </select>
            </div>
          </div>
          
          <div className="text-sm text-gray-600">
            {filteredReports.length} report{filteredReports.length !== 1 ? 's' : ''}
          </div>
        </div>
      </div>

      {/* Generate Report Section */}
      {predictions.length > 0 ? (
        <div className="mb-8">
          <div className="card">
            <div className="flex items-center justify-between mb-4">
              <div>
                <h3 className="text-lg font-semibold text-gray-900">Generate New Report</h3>
                <p className="text-sm text-gray-600">Create a PDF report from your health predictions</p>
              </div>
              <Plus className="w-6 h-6 text-gray-400" />
            </div>
            
            <div className="space-y-3">
              {predictions.slice(0, 3).map((prediction) => (
                <div key={prediction.id} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div className="flex items-center space-x-3">
                    <div className="w-2 h-2 bg-green-500 rounded-full"></div>
                    <div>
                      <p className="text-sm font-medium text-gray-900">
                        Health Score: {prediction.health_score}/100
                      </p>
                      <p className="text-xs text-gray-500">
                        {new Date(prediction.prediction_date).toLocaleDateString()}
                      </p>
                    </div>
                  </div>
                  <button
                    onClick={() => handleGenerateReport(prediction.id)}
                    disabled={generatingReport}
                    className="btn-primary text-sm px-4 py-2 disabled:opacity-50"
                  >
                    {generatingReport ? 'Generating...' : 'Generate Report'}
                  </button>
                </div>
              ))}
            </div>
          </div>
        </div>
      ) : (
        <div className="mb-8">
          <div className="card text-center py-8">
            <FileText className="w-12 h-12 text-gray-400 mx-auto mb-4" />
            <h3 className="text-lg font-semibold text-gray-900 mb-2">
              {!isAuthenticated() ? 'Please Log In' : 'No Health Predictions Available'}
            </h3>
            <p className="text-gray-600 mb-4">
              {!isAuthenticated() 
                ? 'Please log in to generate health predictions and reports.'
                : 'Generate a health prediction first to create reports.'
              }
            </p>
            {!isAuthenticated() ? (
              <a 
                href="/login" 
                className="btn-primary inline-flex items-center space-x-2"
              >
                <Plus className="w-4 h-4" />
                <span>Log In</span>
              </a>
            ) : (
              <a 
                href="/predict" 
                className="btn-primary inline-flex items-center space-x-2"
              >
                <Plus className="w-4 h-4" />
                <span>Generate Health Prediction</span>
              </a>
            )}
          </div>
        </div>
      )}

      {/* Reports List */}
      {loading ? (
        <div className="space-y-4">
          {[...Array(5)].map((_, i) => (
            <div key={i} className="card animate-pulse">
              <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
              <div className="h-3 bg-gray-200 rounded w-1/2"></div>
            </div>
          ))}
        </div>
      ) : filteredReports.length > 0 ? (
        <div className="space-y-4">
          {filteredReports.map((report) => (
            <div key={report.id} className="card hover:shadow-lg transition-shadow">
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <div className="flex items-center space-x-3 mb-2">
                    <h3 className="text-lg font-semibold text-gray-900">{report.title}</h3>
                    <span className={`px-2 py-1 rounded-full text-xs font-medium border ${getReportTypeColor(report.report_type)}`}>
                      {formatReportType(report.report_type)}
                    </span>
                    {report.pdf_generated && (
                      <span className="px-2 py-1 rounded-full text-xs font-medium border text-green-600 bg-green-50 border-green-200">
                        PDF Available
                      </span>
                    )}
                  </div>
                  
                  <div className="flex items-center space-x-4 text-sm text-gray-600 mb-3">
                    <span className="flex items-center space-x-1">
                      <Calendar className="w-4 h-4" />
                      <span>{new Date(report.generated_at).toLocaleDateString()}</span>
                    </span>
                    {report.ai_model && (
                      <span>AI Model: {report.ai_model}</span>
                    )}
                    {report.version && (
                      <span>Version: {report.version}</span>
                    )}
                  </div>
                  
                  {report.tags && report.tags.length > 0 && (
                    <div className="flex flex-wrap gap-2 mb-3">
                      {report.tags.map((tag, index) => (
                        <span key={index} className="px-2 py-1 bg-gray-100 text-gray-600 text-xs rounded-full">
                          {tag}
                        </span>
                      ))}
                    </div>
                  )}
                </div>
                
                <div className="flex items-center space-x-2 ml-4">
                  <button
                    onClick={() => handleViewReport(report.id)}
                    className="p-2 text-gray-400 hover:text-blue-500 transition-colors"
                    title="View report"
                  >
                    <Eye className="w-4 h-4" />
                  </button>
                  
                  <button
                    onClick={() => handleSaveReport(report)}
                    className="p-2 text-gray-400 hover:text-purple-500 transition-colors"
                    title="Save report"
                  >
                    <Download className="w-4 h-4" />
                  </button>
                  
                  {report.pdf_generated && (
                    <button
                      onClick={() => handleDownloadReport(report.id)}
                      className="p-2 text-gray-400 hover:text-green-500 transition-colors"
                      title="Download PDF"
                    >
                      <Download className="w-4 h-4" />
                    </button>
                  )}
                  
                  <button
                    onClick={() => handleDeleteReport(report.id)}
                    className="p-2 text-gray-400 hover:text-red-500 transition-colors"
                    title="Delete report"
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
          <FileText className="w-16 h-16 mx-auto text-gray-300 mb-4" />
          <h3 className="text-lg font-medium text-gray-900 mb-2">No reports found</h3>
          <p className="text-gray-600 mb-4">
            {filterType === 'all' 
              ? "You haven't generated any health reports yet."
              : `No ${formatReportType(filterType).toLowerCase()} reports found.`
            }
          </p>
          {!isAuthenticated() ? (
            <a 
              href="/login" 
              className="btn-primary inline-flex items-center space-x-2"
            >
              <Plus className="w-4 h-4" />
              <span>Log In to Generate Reports</span>
            </a>
          ) : predictions.length > 0 ? (
            <button
              onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}
              className="btn-primary"
            >
              Generate Your First Report
            </button>
          ) : (
            <div>
              <p className="text-sm text-gray-500 mb-4">
                Generate health predictions to create reports automatically.
              </p>
              <a 
                href="/predict" 
                className="btn-primary inline-flex items-center space-x-2"
              >
                <Plus className="w-4 h-4" />
                <span>Generate Health Prediction First</span>
              </a>
            </div>
          )}
        </div>
      )}

      {/* Report Details Modal */}
      {showModal && selectedReport && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg max-w-4xl w-full max-h-[90vh] overflow-y-auto">
            <div className="p-6">
              <div className="flex items-start justify-between mb-6">
                <div>
                  <h2 className="text-2xl font-bold text-gray-900 mb-2">{selectedReport.title}</h2>
                  <div className="flex items-center space-x-4 text-sm text-gray-600">
                    <span className="flex items-center space-x-1">
                      <Calendar className="w-4 h-4" />
                      <span>{new Date(selectedReport.generated_at).toLocaleDateString()}</span>
                    </span>
                    <span className={`px-2 py-1 rounded-full text-xs font-medium border ${getReportTypeColor(selectedReport.report_type)}`}>
                      {formatReportType(selectedReport.report_type)}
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

              {/* Report Content */}
              <div className="space-y-6">
                {selectedReport.content && (
                  <>
                    {/* User Information */}
                    {selectedReport.content.user_info && (
                      <div>
                        <h3 className="text-lg font-semibold text-gray-900 mb-3">Personal Information</h3>
                        <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
                          {Object.entries(selectedReport.content.user_info).map(([key, value]) => (
                            <div key={key} className="p-3 bg-gray-50 rounded-lg">
                              <p className="text-sm font-medium text-gray-600 capitalize">
                                {key.replace('_', ' ')}
                              </p>
                              <p className="text-sm text-gray-900">{value || 'N/A'}</p>
                            </div>
                          ))}
                        </div>
                      </div>
                    )}

                    {/* Lab Data */}
                    {selectedReport.content.lab_data && (
                      <div>
                        <h3 className="text-lg font-semibold text-gray-900 mb-3">Lab Results</h3>
                        <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
                          {Object.entries(selectedReport.content.lab_data).map(([key, value]) => (
                            <div key={key} className="p-3 bg-blue-50 rounded-lg">
                              <p className="text-sm font-medium text-gray-600 capitalize">
                                {key.replace('_', ' ')}
                              </p>
                              <p className="text-sm text-gray-900">{value || 'N/A'}</p>
                            </div>
                          ))}
                        </div>
                      </div>
                    )}

                    {/* Health Summary */}
                    {selectedReport.content.health_summary && (
                      <div>
                        <h3 className="text-lg font-semibold text-gray-900 mb-3">Health Summary</h3>
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                          <div className="space-y-4">
                            <h4 className="font-medium text-gray-900">Overall Scores</h4>
                            <div className="grid grid-cols-2 gap-4">
                              <div className="text-center p-4 bg-green-50 rounded-lg">
                                <p className="text-2xl font-bold text-green-600">
                                  {selectedReport.content.health_summary.overall_health_score}
                                </p>
                                <p className="text-sm text-gray-600">Health Score</p>
                              </div>
                              <div className="text-center p-4 bg-blue-50 rounded-lg">
                                <p className="text-2xl font-bold text-blue-600">
                                  {selectedReport.content.health_summary.lifestyle_score}
                                </p>
                                <p className="text-sm text-gray-600">Lifestyle Score</p>
                              </div>
                            </div>
                          </div>
                          
                          <div className="space-y-4">
                            <h4 className="font-medium text-gray-900">Disease Probabilities</h4>
                            <div className="space-y-2">
                              {selectedReport.content.health_summary.disease_probabilities && 
                                Object.entries(selectedReport.content.health_summary.disease_probabilities).map(([disease, percentage]) => (
                                  <div key={disease} className="flex items-center justify-between p-2 bg-gray-50 rounded">
                                    <span className="text-sm font-medium text-gray-700 capitalize">
                                      {disease.replace('_', ' ')}
                                    </span>
                                    <span className="text-sm font-bold text-red-600">
                                      {percentage ? `${percentage.toFixed(1)}%` : 'N/A'}
                                    </span>
                                  </div>
                                ))
                              }
                            </div>
                          </div>
                        </div>
                      </div>
                    )}

                    {/* Prediction Data */}
                    {selectedReport.content.prediction_data && (
                      <div>
                        <h3 className="text-lg font-semibold text-gray-900 mb-3">Detailed Health Assessment</h3>
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                          {/* Health Scores */}
                          <div className="space-y-4">
                            <h4 className="font-medium text-gray-900">Health Scores</h4>
                            <div className="grid grid-cols-2 gap-4">
                              <div className="text-center p-4 bg-green-50 rounded-lg">
                                <p className="text-2xl font-bold text-green-600">
                                  {selectedReport.content.prediction_data.health_score}
                                </p>
                                <p className="text-sm text-gray-600">Health Score</p>
                              </div>
                              <div className="text-center p-4 bg-blue-50 rounded-lg">
                                <p className="text-2xl font-bold text-blue-600">
                                  {selectedReport.content.prediction_data.lifestyle_score}
                                </p>
                                <p className="text-sm text-gray-600">Lifestyle Score</p>
                              </div>
                            </div>
                          </div>

                          {/* Health Risks */}
                          <div className="space-y-4">
                            <h4 className="font-medium text-gray-900">Health Risks</h4>
                            <div className="space-y-2">
                              {selectedReport.content.prediction_data.risks && 
                                Object.entries(selectedReport.content.prediction_data.risks).map(([condition, risk]) => (
                                  <div key={condition} className="flex items-center justify-between p-2 bg-gray-50 rounded">
                                    <span className="text-sm font-medium text-gray-700 capitalize">
                                      {condition.replace('_', ' ')}
                                    </span>
                                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                                      risk === 'low' ? 'text-green-600 bg-green-50' :
                                      risk === 'medium' ? 'text-yellow-600 bg-yellow-50' :
                                      'text-red-600 bg-red-50'
                                    }`}>
                                      {risk}
                                    </span>
                                  </div>
                                ))
                              }
                            </div>
                          </div>
                        </div>

                        {/* AI Tips */}
                        {selectedReport.content.health_summary?.ai_recommendations && (
                          <div className="mt-6">
                            <h4 className="font-medium text-gray-900 mb-3">AI Recommendations</h4>
                            <ul className="space-y-2">
                              {selectedReport.content.health_summary.ai_recommendations.map((tip, index) => (
                                <li key={index} className="flex items-start space-x-2">
                                  <div className="w-2 h-2 bg-primary-600 rounded-full mt-2 flex-shrink-0"></div>
                                  <span className="text-gray-700">{tip}</span>
                                </li>
                              ))}
                            </ul>
                          </div>
                        )}

                        {/* Confidence Level */}
                        {selectedReport.content.health_summary?.confidence_level && (
                          <div className="mt-6">
                            <h4 className="font-medium text-gray-900 mb-3">AI Confidence Level</h4>
                            <div className="flex items-center space-x-4">
                              <div className="flex-1 bg-gray-200 rounded-full h-2">
                                <div 
                                  className="bg-green-500 h-2 rounded-full" 
                                  style={{ width: `${selectedReport.content.health_summary.confidence_level * 100}%` }}
                                ></div>
                              </div>
                              <span className="text-sm font-medium text-gray-700">
                                {Math.round(selectedReport.content.health_summary.confidence_level * 100)}%
                              </span>
                            </div>
                          </div>
                        )}
                      </div>
                    )}
                  </>
                )}
              </div>

              <div className="flex justify-end mt-8 space-x-4">
                <button
                  onClick={() => handleSaveReport(selectedReport)}
                  className="btn-primary flex items-center space-x-2"
                >
                  <Download className="w-4 h-4" />
                  <span>Save Report</span>
                </button>
                {selectedReport.pdf_generated && (
                  <button
                    onClick={() => handleDownloadReport(selectedReport.id)}
                    className="btn-success flex items-center space-x-2"
                  >
                    <Download className="w-4 h-4" />
                    <span>Download PDF</span>
                  </button>
                )}
                <button
                  onClick={() => setShowModal(false)}
                  className="btn-secondary"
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

export default Reports;


