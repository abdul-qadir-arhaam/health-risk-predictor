from flask import Blueprint, request, jsonify, Response
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.user import User
from models.profile import Profile
from models.prediction import Prediction
from models.report import Report
from models.lab_result import LabResult
from datetime import datetime
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from io import BytesIO

reports_bp = Blueprint('reports', __name__)

def generate_pdf_content(report):
    """Generate PDF content from report data"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    
    # Get styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=1,  # Center alignment
        textColor=colors.darkblue
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=12,
        textColor=colors.darkblue
    )
    
    normal_style = styles['Normal']
    
    # Build content
    story = []
    
    # Title
    story.append(Paragraph("COMPREHENSIVE HEALTH REPORT", title_style))
    story.append(Spacer(1, 12))
    
    # Report metadata
    story.append(Paragraph(f"<b>Report Title:</b> {report.title}", normal_style))
    story.append(Paragraph(f"<b>Generated:</b> {report.generated_at.strftime('%B %d, %Y at %I:%M %p')}", normal_style))
    story.append(Paragraph(f"<b>AI Model:</b> {report.ai_model or 'N/A'}", normal_style))
    story.append(Spacer(1, 20))
    
    # Personal Information
    if report.content.get('user_info'):
        story.append(Paragraph("PERSONAL INFORMATION", heading_style))
        user_info = report.content['user_info']
        
        # Create table for user info
        user_data = [
            ['Name', user_info.get('name', 'N/A')],
            ['Email', user_info.get('email', 'N/A')],
            ['Age', str(user_info.get('age', 'N/A'))],
            ['Gender', user_info.get('gender', 'N/A')],
            ['Weight', f"{user_info.get('weight', 'N/A')} kg"],
            ['Height', f"{user_info.get('height', 'N/A')} cm"],
            ['BMI', str(user_info.get('bmi', 'N/A'))],
            ['Activity Level', user_info.get('activity_level', 'N/A')],
            ['Diet Type', user_info.get('diet_type', 'N/A')],
            ['Sleep Pattern', user_info.get('sleep_pattern', 'N/A')],
            ['Smoking Habit', user_info.get('smoking_habit', 'N/A')],
            ['Drinking Habit', user_info.get('drinking_habit', 'N/A')]
        ]
        
        user_table = Table(user_data, colWidths=[2*inch, 3*inch])
        user_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('BACKGROUND', (1, 0), (1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(user_table)
        story.append(Spacer(1, 20))
    
    # Lab Results
    if report.content.get('lab_data'):
        story.append(Paragraph("LAB RESULTS", heading_style))
        lab_data = report.content['lab_data']
        
        lab_table_data = [['Test', 'Value', 'Unit']]
        for key, value in lab_data.items():
            if value is not None:
                lab_table_data.append([key.replace('_', ' ').title(), str(value), ''])
        
        if len(lab_table_data) > 1:
            lab_table = Table(lab_table_data, colWidths=[2*inch, 1.5*inch, 1*inch])
            lab_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(lab_table)
        else:
            story.append(Paragraph("No lab results available", normal_style))
        
        story.append(Spacer(1, 20))
    
    # Health Summary
    if report.content.get('health_summary'):
        story.append(Paragraph("HEALTH SUMMARY", heading_style))
        health_summary = report.content['health_summary']
        
        # Health Scores
        story.append(Paragraph("<b>Overall Health Score:</b> " + str(health_summary.get('overall_health_score', 'N/A')) + "/100", normal_style))
        story.append(Paragraph("<b>Lifestyle Score:</b> " + str(health_summary.get('lifestyle_score', 'N/A')) + "/100", normal_style))
        story.append(Spacer(1, 12))
        
        # Disease Probabilities
        if health_summary.get('disease_probabilities'):
            story.append(Paragraph("<b>Disease Probabilities:</b>", normal_style))
            for disease, percentage in health_summary['disease_probabilities'].items():
                if percentage is not None:
                    story.append(Paragraph(f"• {disease.replace('_', ' ').title()}: {percentage:.1f}%", normal_style))
            story.append(Spacer(1, 12))
        
        # AI Recommendations
        if health_summary.get('ai_recommendations'):
            story.append(Paragraph("<b>AI Recommendations:</b>", normal_style))
            for i, recommendation in enumerate(health_summary['ai_recommendations'], 1):
                story.append(Paragraph(f"{i}. {recommendation}", normal_style))
            story.append(Spacer(1, 12))
        
        # Confidence Level
        if health_summary.get('confidence_level'):
            confidence = health_summary['confidence_level']
            story.append(Paragraph(f"<b>AI Confidence Level:</b> {confidence:.1%}", normal_style))
        
        story.append(Spacer(1, 20))
    
    # Health Risks
    if report.content.get('prediction_data', {}).get('risks'):
        story.append(Paragraph("HEALTH RISKS", heading_style))
        risks = report.content['prediction_data']['risks']
        
        risk_data = [['Condition', 'Risk Level']]
        for condition, risk in risks.items():
            risk_data.append([condition.replace('_', ' ').title(), risk.title()])
        
        risk_table = Table(risk_data, colWidths=[3*inch, 2*inch])
        risk_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkred),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(risk_table)
        story.append(Spacer(1, 20))
    
    # Footer
    story.append(Spacer(1, 30))
    story.append(Paragraph("--- End of Report ---", normal_style))
    story.append(Paragraph("Generated by HealthApp AI System", normal_style))
    
    # Build PDF
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()

@reports_bp.route('/<int:prediction_id>', methods=['POST'])
@jwt_required()
def generate_report(prediction_id):
    """Generate PDF report for a specific prediction"""
    try:
        user_id = get_jwt_identity()
        print(f"Generating report for prediction {prediction_id} for user {user_id}")
        
        # Get prediction
        prediction = Prediction.query.filter_by(id=prediction_id, user_id=user_id).first()
        if not prediction:
            print(f"Prediction {prediction_id} not found for user {user_id}")
            return jsonify({'message': 'Prediction not found'}), 404
        
        # Get user and profile data
        user = User.query.get(user_id)
        if not user:
            print(f"User {user_id} not found")
            return jsonify({'message': 'User not found'}), 404
            
        profile = Profile.query.filter_by(user_id=user_id).first()
        if not profile:
            print(f"Profile not found for user {user_id}")
            return jsonify({'message': 'User profile not found. Please complete your profile first.'}), 400
        
        # Get latest lab results
        lab_result = LabResult.query.filter_by(user_id=user_id)\
            .order_by(LabResult.recorded_at.desc()).first()
        print(f"Lab result found: {lab_result is not None}")
        
        # Create comprehensive report content
        # Calculate BMI safely
        bmi = None
        if profile.weight and profile.height:
            try:
                bmi = round(profile.weight / ((profile.height/100) ** 2), 1)
            except (TypeError, ZeroDivisionError):
                bmi = None
        
        report_content = {
            'user_info': {
                'name': f"{user.first_name} {user.last_name}",
                'email': user.email,
                'age': profile.get_age(),
                'gender': profile.gender,
                'weight': profile.weight,
                'height': profile.height,
                'bmi': bmi,
                'activity_level': profile.activity_level,
                'diet_type': profile.diet_type,
                'sleep_pattern': profile.sleep_pattern,
                'smoking_habit': profile.smoking_habit,
                'drinking_habit': profile.drinking_habit
            },
            'lab_data': lab_result.to_dict() if lab_result else None,
            'prediction_data': prediction.to_dict(),
            'health_summary': {
                'overall_health_score': prediction.health_score,
                'lifestyle_score': prediction.lifestyle_score,
                'risk_levels': prediction.risks,
                'disease_probabilities': {
                    'heart_disease': prediction.heart_disease_percentage,
                    'diabetes': prediction.diabetes_percentage,
                    'obesity': prediction.obesity_percentage
                },
                'ai_recommendations': prediction.tips,
                'confidence_level': prediction.confidence
            },
            'generated_at': datetime.utcnow().isoformat(),
            'report_metadata': {
                'ai_model': prediction.ai_model,
                'prediction_date': prediction.prediction_date.isoformat() if prediction.prediction_date else None
            }
        }
        
        # Save report to database
        report = Report(
            user_id=user_id,
            prediction_id=prediction_id,
            report_type='health_summary',
            title=f'Comprehensive Health Report - {datetime.utcnow().strftime("%B %d, %Y")}',
            content=report_content,
            pdf_generated=True,  # Mark as generated since we have content
            ai_model=prediction.ai_model,
            tags=['health_assessment', 'ai_generated', 'comprehensive']
        )
        
        db.session.add(report)
        db.session.commit()
        
        print(f"Report generated successfully with ID: {report.id}")
        return jsonify({
            'message': 'Report generated successfully',
            'report': report.to_dict()
        }), 201
        
    except Exception as e:
        print(f"Error generating report: {str(e)}")
        db.session.rollback()
        return jsonify({'message': 'Error generating report', 'error': str(e)}), 500

@reports_bp.route('/', methods=['GET'])
@jwt_required()
def get_user_reports():
    """Get user's reports"""
    try:
        user_id = get_jwt_identity()
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        reports = Report.query.filter_by(user_id=user_id)\
            .order_by(Report.generated_at.desc())\
            .paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'reports': [report.to_dict() for report in reports.items],
            'total': reports.total,
            'pages': reports.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching reports', 'error': str(e)}), 500

@reports_bp.route('/<int:report_id>/download', methods=['GET'])
@jwt_required()
def download_report(report_id):
    """Download PDF report"""
    try:
        user_id = get_jwt_identity()
        
        # Get report
        report = Report.query.filter_by(id=report_id, user_id=user_id).first()
        if not report:
            return jsonify({'message': 'Report not found'}), 404
        
        # Generate PDF content
        pdf_content = generate_pdf_content(report)
        
        # Return PDF response
        return Response(
            pdf_content,
            mimetype='application/pdf',
            headers={
                'Content-Disposition': f'attachment; filename=health_report_{report_id}.pdf',
                'Content-Type': 'application/pdf'
            }
        )
        
    except Exception as e:
        print(f"Error generating PDF: {str(e)}")
        return jsonify({'message': 'Error generating PDF report', 'error': str(e)}), 500

@reports_bp.route('/<int:report_id>', methods=['GET'])
@jwt_required()
def get_report(report_id):
    """Get specific report details"""
    try:
        user_id = get_jwt_identity()
        
        report = Report.query.filter_by(id=report_id, user_id=user_id).first()
        if not report:
            return jsonify({'message': 'Report not found'}), 404
        
        return jsonify({
            'report': report.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Error fetching report', 'error': str(e)}), 500

@reports_bp.route('/<int:report_id>', methods=['DELETE'])
@jwt_required()
def delete_report(report_id):
    """Delete a report"""
    try:
        user_id = get_jwt_identity()
        
        report = Report.query.filter_by(id=report_id, user_id=user_id).first()
        if not report:
            return jsonify({'message': 'Report not found'}), 404
        
        db.session.delete(report)
        db.session.commit()
        
        return jsonify({'message': 'Report deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Error deleting report', 'error': str(e)}), 500
