import os
from flask import Blueprint, request, jsonify, current_app, render_template
from werkzeug.utils import secure_filename
from app.services.omr import evaluate_sheet
from app.models.result import Result
from app import db

omr_bp = Blueprint('omr', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@omr_bp.route('/upload', methods=['GET', 'POST'])
def upload_omr():
    if request.method == 'POST':
        if 'sheet' not in request.files:
            return "No file part", 400

        file = request.files['sheet']
        if file.filename == '':
            return "No selected file", 400

        if not allowed_file(file.filename):
            return "Unsupported file type. Please upload an image file (PNG, JPG, JPEG, BMP).", 400

        filename = secure_filename(file.filename)
        upload_folder = current_app.config['UPLOAD_FOLDER']
        os.makedirs(upload_folder, exist_ok=True)
        filepath = os.path.join(upload_folder, filename)

        file.save(filepath)
        print(f"File saved to: {filepath}")

        try:
            result_data = evaluate_sheet(filepath)
        except FileNotFoundError as e:
            return str(e), 400
        except Exception as e:
            return f"Server error: {e}", 500

        result = Result(
            student_id=None,
            subject1=result_data['scores']['Math'],
            subject2=result_data['scores']['Physics'],
            subject3=result_data['scores']['Chemistry'],
            subject4=result_data['scores']['Biology'],
            subject5=result_data['scores']['GK'],
            total=result_data['total'],
            filename=filename
        )
        db.session.add(result)
        db.session.commit()

        return jsonify(result_data)
    else:
        return render_template('upload.html')

@omr_bp.route('/results')
def results():
    all_results = Result.query.all()
    return render_template('results.html', results=all_results)
