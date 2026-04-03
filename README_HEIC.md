# HEIC to PNG Converter Web Tool

A web-based tool for converting Apple HEIC/HEIF images to PNG format with maximum information retention.

## Features

- **Web-based Interface**: Upload HEIC files through a modern, responsive web interface
- **Maximum Quality**: Preserves image quality and metadata during conversion
- **Multiple Conversion Methods**: Supports pyheif, heif-convert, and ImageMagick
- **File Management**: Automatic cleanup of old files
- **Error Handling**: Detailed error messages for conversion issues
- **Cross-Platform**: Works on macOS, Linux, and Windows

## Installation

### 1. Install Required System Libraries

#### macOS (using Homebrew):
```bash
# Install libheif for HEIC support
brew install libheif

# Optional: Install ImageMagick for alternative conversion
brew install imagemagick
```

#### Linux (Ubuntu/Debian):
```bash
# Install libheif development libraries
sudo apt-get update
sudo apt-get install libheif-dev

# Optional: Install heif-convert or ImageMagick
sudo apt-get install libheif-examples imagemagick
```

#### Windows:
- Install libheif from [github.com/strukturag/libheif](https://github.com/strukturag/libheif)
- Or install ImageMagick from [imagemagick.org](https://imagemagick.org/)

### 2. Install Python Dependencies

```bash
# Navigate to project directory
cd /path/to/testproject

# Install Python packages
pip install -r requirements.txt
```

If you prefer to install packages individually:
```bash
pip install Flask Werkzeug Pillow pyheif
```

## Usage

### 1. Start the Web Server

```bash
# Run the Flask application
python3 app.py
```

The server will start at `http://localhost:5000`

### 2. Access the Web Interface

1. Open your browser and go to `http://localhost:5000`
2. Drag & drop a HEIC file or click "Browse Files"
3. Wait for the conversion to complete
4. Download the converted PNG file

## Supported File Formats

- **Input**: `.heic`, `.heif` (Apple HEIC format)
- **Output**: `.png` (Portable Network Graphics)

## Technical Details

### Conversion Methods (in order of preference):

1. **pyheif** (Recommended): Direct Python binding to libheif
   - Best quality preservation
   - Full metadata support
   - Requires `libheif` system library

2. **heif-convert**: Command-line tool from libheif
   - Good quality
   - Fast conversion
   - Requires `libheif-examples` package

3. **ImageMagick**: Universal image conversion tool
   - Widely available
   - Good compatibility
   - May have slight quality differences

### File Size Limits

- Maximum upload size: **16MB**
- Automatic cleanup: Files older than 1 hour are deleted
- Temporary files stored in `uploads/` and `converted/` directories

## Troubleshooting

### "No HEIC conversion method available"

This error means none of the conversion methods are installed. Try:

```bash
# macOS
brew install libheif
pip install pyheif pillow

# Ubuntu/Debian
sudo apt-get install libheif-dev libheif-examples
pip install pyheif pillow
```

### "Conversion failed" or "Server error"

1. Check if the HEIC file is valid
2. Ensure you have sufficient disk space
3. Check server logs for detailed error messages

### Large file support

If you need to convert files larger than 16MB, modify `app.py`:

```python
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB
```

### Permission issues

Ensure the application has write permissions to create `uploads/` and `converted/` directories.

## API Endpoints

- `GET /`: Main web interface
- `POST /upload`: File upload and conversion endpoint
- `GET /download/<filename>`: Download converted PNG file
- `POST /cleanup`: Manual cleanup of temporary files

## Development

### Project Structure

```
testproject/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web interface
├── uploads/              # Temporary uploaded files
├── converted/            # Temporary converted files
└── README_HEIC.md        # This file
```

### Adding New Conversion Methods

Edit the `convert_heic_to_png()` function in `app.py` to add additional conversion methods.

## Performance Tips

1. **Use pyheif**: It's the fastest and highest quality method
2. **Enable cleanup**: Automatic cleanup prevents disk space issues
3. **Monitor logs**: Check Flask logs for conversion performance

## Security Notes

- Files are deleted after 1 hour
- File names are sanitized before processing
- Maximum file size limit prevents DoS attacks
- No persistent storage of uploaded files

## License

This tool is provided as-is for personal and educational use.

## Acknowledgments

- [libheif](https://github.com/strukturag/libheif) - HEIF/HEIC codec
- [pyheif](https://github.com/carsales/pyheif) - Python bindings for libheif
- [Flask](https://flask.palletsprojects.com/) - Web framework
- [Pillow](https://python-pillow.org/) - Image processing