#!/usr/bin/env python3
"""
HEIC to PNG Converter Web Application
A Flask-based web tool to convert Apple HEIC images to PNG format.
"""

import os
import io
from pathlib import Path
from flask import Flask, render_template, request, send_file, jsonify, redirect, url_for
from werkzeug.utils import secure_filename
import logging

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = '/tmp/heic_converter/uploads'
app.config['CONVERTED_FOLDER'] = '/tmp/heic_converter/converted'
app.config['ALLOWED_EXTENSIONS'] = {'heic', 'heif'}

# Create necessary directories
for folder in [app.config['UPLOAD_FOLDER'], app.config['CONVERTED_FOLDER']]:
    os.makedirs(folder, exist_ok=True)
    logger.info(f"Ensured directory exists: {folder}")

def allowed_file(filename):
    """Check if file has an allowed extension."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def convert_heic_to_png(heic_path, png_path):
    """
    Convert HEIC image to PNG format.

    Args:
        heic_path: Path to input HEIC file
        png_path: Path to output PNG file

    Returns:
        bool: True if conversion successful, False otherwise
    """
    import subprocess

    def optimize_png(png_path):
        """Optimize PNG file size using PIL if available."""
        try:
            from PIL import Image
            import os
            logger.info(f"Optimizing PNG file: {png_path}")
            with Image.open(png_path) as img:
                # Remove alpha channel if fully opaque
                if img.mode == 'RGBA':
                    alpha = img.getchannel('A')
                    if all(v == 255 for v in alpha.getdata()):
                        img = img.convert('RGB')
                        logger.info("Removed unnecessary alpha channel")
                elif img.mode == 'LA':
                    alpha = img.getchannel('A')
                    if all(v == 255 for v in alpha.getdata()):
                        img = img.convert('L')
                        logger.info("Removed unnecessary alpha channel from grayscale")
                # Save with maximum compression
                img.save(png_path, "PNG", optimize=True, compress_level=9)
                logger.info(f"PNG optimization completed: {png_path}")
        except Exception as e:
            logger.warning(f"PNG optimization failed (non-critical): {str(e)}")
            # Continue without optimization
            pass

    # Method 1: Try pyheif
    try:
        import pyheif
        from PIL import Image

        logger.info(f"Converting {heic_path} to {png_path} using pyheif")

        # Read HEIC file
        heif_file = pyheif.read(heic_path)

        # Convert to PIL Image
        image = Image.frombytes(
            heif_file.mode,
            heif_file.size,
            heif_file.data,
            "raw",
            heif_file.mode,
            heif_file.stride,
        )

        # Optimize PNG output
        # Remove alpha channel if fully opaque
        if image.mode == 'RGBA':
            # Check if alpha channel is fully opaque (all 255)
            alpha = image.getchannel('A')
            if all(v == 255 for v in alpha.getdata()):
                image = image.convert('RGB')
                logger.info("Removed unnecessary alpha channel")
        elif image.mode == 'LA':
            # Grayscale with alpha
            alpha = image.getchannel('A')
            if all(v == 255 for v in alpha.getdata()):
                image = image.convert('L')
                logger.info("Removed unnecessary alpha channel from grayscale")

        # Save as PNG with maximum compression
        image.save(png_path, "PNG", optimize=True, compress_level=9)
        logger.info(f"Conversion successful with pyheif: {png_path}")
        return True

    except Exception as e:
        logger.warning(f"pyheif conversion failed: {str(e)}. Trying fallback methods...")

    # Method 2: Try heif-convert
    try:
        # Check if heif-convert is available
        result = subprocess.run(['which', 'heif-convert'],
                              capture_output=True, text=True)
        if result.returncode == 0:
            logger.info("Using heif-convert for conversion")
            subprocess.run(['heif-convert', heic_path, png_path],
                         check=True, capture_output=True)

            # Check if output file exists (heif-convert may add -1, -2 suffixes)
            if not os.path.exists(png_path):
                # Try to find the first output file (with -1 suffix)
                base, ext = os.path.splitext(png_path)
                first_output = f"{base}-1{ext}"
                if os.path.exists(first_output):
                    os.rename(first_output, png_path)
                    logger.info(f"Renamed {first_output} to {png_path}")

                    # Clean up any other numbered outputs
                    i = 2
                    while True:
                        other_output = f"{base}-{i}{ext}"
                        if os.path.exists(other_output):
                            os.remove(other_output)
                            logger.info(f"Removed extra output: {other_output}")
                            i += 1
                        else:
                            break

            logger.info(f"Conversion successful with heif-convert: {png_path}")
            # Optimize PNG file size
            optimize_png(png_path)
            return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        logger.warning(f"heif-convert conversion failed: {str(e)}")

    # Method 3: Try ImageMagick convert
    try:
        logger.info("Trying ImageMagick for conversion")
        subprocess.run(['convert', heic_path, png_path],
                     check=True, capture_output=True)
        logger.info(f"Conversion successful with ImageMagick: {png_path}")
        # Optimize PNG file size
        optimize_png(png_path)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        logger.warning(f"ImageMagick conversion failed: {str(e)}")

    logger.error("All HEIC conversion methods failed")
    return False

@app.route('/')
def index():
    """Render the main upload page."""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and conversion."""
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not allowed. Please upload HEIC/HEIF files.'}), 400

    try:
        # Save uploaded file
        filename = secure_filename(file.filename)
        upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(upload_path)
        logger.info(f"File saved: {upload_path}")

        # Generate output filename
        base_name = os.path.splitext(filename)[0]
        output_filename = f"{base_name}.png"
        output_path = os.path.join(app.config['CONVERTED_FOLDER'], output_filename)

        # Convert HEIC to PNG
        if convert_heic_to_png(upload_path, output_path):
            # Return download URL
            download_url = url_for('download_file', filename=output_filename)
            return jsonify({
                'success': True,
                'message': 'Conversion successful',
                'download_url': download_url,
                'filename': output_filename
            })
        else:
            # Clean up uploaded file
            if os.path.exists(upload_path):
                os.remove(upload_path)
            return jsonify({
                'error': 'Conversion failed. Please ensure you have the necessary conversion tools installed.'
            }), 500

    except Exception as e:
        logger.error(f"Upload error: {str(e)}")
        # Clean up any partial files
        for path in [upload_path, output_path]:
            if 'path' in locals() and path and os.path.exists(path):
                os.remove(path)
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/download/<filename>')
def download_file(filename):
    """Serve converted PNG file for download."""
    file_path = os.path.join(app.config['CONVERTED_FOLDER'], filename)

    if not os.path.exists(file_path):
        return jsonify({'error': 'File not found'}), 404

    # Send file for download
    return send_file(
        file_path,
        as_attachment=True,
        download_name=filename,
        mimetype='image/png'
    )

@app.route('/cleanup', methods=['POST'])
def cleanup():
    """Clean up uploaded and converted files."""
    try:
        import shutil
        import time

        # Delete files older than 1 hour
        current_time = time.time()
        deleted_files = []

        for folder in [app.config['UPLOAD_FOLDER'], app.config['CONVERTED_FOLDER']]:
            if os.path.exists(folder):
                for filename in os.listdir(folder):
                    file_path = os.path.join(folder, filename)
                    try:
                        if os.path.isfile(file_path):
                            # Check file age
                            file_age = current_time - os.path.getmtime(file_path)
                            if file_age > 3600:  # 1 hour
                                os.remove(file_path)
                                deleted_files.append(filename)
                    except Exception as e:
                        logger.error(f"Error deleting {file_path}: {e}")

        return jsonify({
            'success': True,
            'message': f'Cleaned up {len(deleted_files)} old files',
            'deleted_files': deleted_files
        })

    except Exception as e:
        logger.error(f"Cleanup error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.errorhandler(413)
def too_large(error):
    """Handle file too large error."""
    return jsonify({'error': 'File too large. Maximum size is 16MB.'}), 413

if __name__ == '__main__':
    # Print installation instructions if pyheif is not available
    try:
        import pyheif
        import PIL
        logger.info("pyheif and PIL are available")
    except ImportError as e:
        logger.warning(f"Missing dependency: {e}")
        print("\n" + "="*60)
        print("IMPORTANT: HEIC conversion requires additional packages")
        print("="*60)
        print("\nInstall required packages:")
        print("1. Install libheif (required for pyheif):")
        print("   - macOS: brew install libheif")
        print("   - Ubuntu/Debian: sudo apt-get install libheif-dev")
        print("\n2. Install Python packages:")
        print("   pip install pyheif pillow")
        print("\n3. Alternative: Install ImageMagick or heif-convert")
        print("   - macOS: brew install imagemagick")
        print("   - Ubuntu/Debian: sudo apt-get install libheif-examples")
        print("="*60 + "\n")

    # Run the app
    port = int(os.environ.get('PORT', 5001))
    debug = os.environ.get('FLASK_ENV') != 'production'
    app.run(host='0.0.0.0', port=port, debug=debug)