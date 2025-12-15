"""
Flask File Server - Network-accessible file browser
"""

from flask import Flask, render_template, send_file, jsonify, abort, request
import os
import mimetypes
from datetime import datetime
from pathlib import Path
import humanize

# ============================================
# CONFIGURATION - SET YOUR FOLDER PATH HERE
# ============================================
# Default: User's Documents folder
FOLDER_PATH = os.path.expanduser("/Users/Mussab/Downloads")
# Examples:
# Windows: FOLDER_PATH = "C:/Users/Mussab/Documents"
# macOS: FOLDER_PATH = "/Users/Mussab/Documents"
# Linux: FOLDER_PATH = "/home/mussab/documents"

app = Flask(__name__)

# Security: Ensure the folder path is absolute and exists
FOLDER_PATH = os.path.abspath(FOLDER_PATH)
if not os.path.exists(FOLDER_PATH):
    raise ValueError(f"Folder path does not exist: {FOLDER_PATH}")


def is_safe_path(base_path, requested_path):
    """Prevent directory traversal attacks"""
    base = os.path.abspath(base_path)
    requested = os.path.abspath(requested_path)
    return requested.startswith(base)


def get_file_icon(filename):
    """Return icon class based on file type"""
    ext = os.path.splitext(filename)[1].lower()

    icon_map = {
        # Documents
        '.pdf': 'fa-file-pdf',
        '.doc': 'fa-file-word',
        '.docx': 'fa-file-word',
        '.txt': 'fa-file-text',
        '.rtf': 'fa-file-text',
        # Spreadsheets
        '.xls': 'fa-file-excel',
        '.xlsx': 'fa-file-excel',
        '.csv': 'fa-file-excel',
        # Presentations
        '.ppt': 'fa-file-powerpoint',
        '.pptx': 'fa-file-powerpoint',
        # Images
        '.jpg': 'fa-file-image',
        '.jpeg': 'fa-file-image',
        '.png': 'fa-file-image',
        '.gif': 'fa-file-image',
        '.bmp': 'fa-file-image',
        '.svg': 'fa-file-image',
        '.webp': 'fa-file-image',
        # Videos
        '.mp4': 'fa-file-video',
        '.avi': 'fa-file-video',
        '.mov': 'fa-file-video',
        '.mkv': 'fa-file-video',
        '.webm': 'fa-file-video',
        # Audio
        '.mp3': 'fa-file-audio',
        '.wav': 'fa-file-audio',
        '.flac': 'fa-file-audio',
        '.m4a': 'fa-file-audio',
        # Archives
        '.zip': 'fa-file-archive',
        '.rar': 'fa-file-archive',
        '.7z': 'fa-file-archive',
        '.tar': 'fa-file-archive',
        '.gz': 'fa-file-archive',
        # Code
        '.py': 'fa-file-code',
        '.js': 'fa-file-code',
        '.html': 'fa-file-code',
        '.css': 'fa-file-code',
        '.java': 'fa-file-code',
        '.cpp': 'fa-file-code',
        '.c': 'fa-file-code',
        '.php': 'fa-file-code',
        '.json': 'fa-file-code',
        '.xml': 'fa-file-code',
    }

    return icon_map.get(ext, 'fa-file')


def get_file_info(filepath):
    """Get file information including size, modified date, and type"""
    stats = os.stat(filepath)
    is_dir = os.path.isdir(filepath)

    return {
        'name': os.path.basename(filepath),
        'path': filepath,
        'is_dir': is_dir,
        'size': stats.st_size if not is_dir else 0,
        'size_human': humanize.naturalsize(stats.st_size) if not is_dir else '-',
        'modified': stats.st_mtime,
        'modified_human': humanize.naturaltime(datetime.fromtimestamp(stats.st_mtime)),
        'modified_date': datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
        'icon': 'fa-folder' if is_dir else get_file_icon(os.path.basename(filepath)),
        'mime_type': 'folder' if is_dir else mimetypes.guess_type(filepath)[0] or 'application/octet-stream'
    }


@app.route('/')
def index():
    """Root route - browse the configured folder"""
    return browse('')


@app.route('/browse/')
@app.route('/browse/<path:subpath>')
def browse(subpath=''):
    """Browse files and folders"""
    # Construct the full path
    if subpath:
        full_path = os.path.join(FOLDER_PATH, subpath)
    else:
        full_path = FOLDER_PATH

    # Security check
    if not is_safe_path(FOLDER_PATH, full_path):
        abort(403, "Access denied")

    if not os.path.exists(full_path):
        abort(404, "Path not found")

    # If it's a file, download it
    if os.path.isfile(full_path):
        return send_file(full_path, as_attachment=True)

    # List directory contents
    try:
        items = []
        for entry in os.listdir(full_path):
            entry_path = os.path.join(full_path, entry)
            try:
                items.append(get_file_info(entry_path))
            except (OSError, PermissionError):
                # Skip files we can't access
                continue

        # Create breadcrumb navigation
        breadcrumbs = []
        if subpath:
            parts = subpath.split('/')
            current_path = ''
            for part in parts:
                current_path = os.path.join(current_path, part)
                breadcrumbs.append({
                    'name': part,
                    'path': current_path
                })

        return render_template('index.html',
                               items=items,
                               current_path=subpath,
                               breadcrumbs=breadcrumbs,
                               folder_name=os.path.basename(FOLDER_PATH) if not subpath else os.path.basename(full_path))

    except PermissionError:
        abort(403, "Permission denied")


@app.route('/api/files/')
@app.route('/api/files/<path:subpath>')
def api_files(subpath=''):
    """API endpoint for getting file list as JSON"""
    if subpath:
        full_path = os.path.join(FOLDER_PATH, subpath)
    else:
        full_path = FOLDER_PATH

    if not is_safe_path(FOLDER_PATH, full_path):
        return jsonify({'error': 'Access denied'}), 403

    if not os.path.exists(full_path):
        return jsonify({'error': 'Path not found'}), 404

    try:
        items = []
        for entry in os.listdir(full_path):
            entry_path = os.path.join(full_path, entry)
            try:
                items.append(get_file_info(entry_path))
            except (OSError, PermissionError):
                continue

        return jsonify({'items': items, 'path': subpath})

    except PermissionError:
        return jsonify({'error': 'Permission denied'}), 403


@app.route('/download/<path:filepath>')
def download(filepath):
    """Download a file"""
    full_path = os.path.join(FOLDER_PATH, filepath)

    if not is_safe_path(FOLDER_PATH, full_path):
        abort(403, "Access denied")

    if not os.path.exists(full_path) or os.path.isdir(full_path):
        abort(404, "File not found")

    return send_file(full_path, as_attachment=True)


@app.route('/preview/<path:filepath>')
def preview(filepath):
    """Preview a file (for images, PDFs, text files)"""
    full_path = os.path.join(FOLDER_PATH, filepath)

    if not is_safe_path(FOLDER_PATH, full_path):
        abort(403, "Access denied")

    if not os.path.exists(full_path) or os.path.isdir(full_path):
        abort(404, "File not found")

    mime_type, _ = mimetypes.guess_type(full_path)

    # Serve file inline for preview
    return send_file(full_path, mimetype=mime_type)


@app.route('/details/<path:filepath>')
def details(filepath):
    """Get detailed information about a file"""
    full_path = os.path.join(FOLDER_PATH, filepath)

    if not is_safe_path(FOLDER_PATH, full_path):
        return jsonify({'error': 'Access denied'}), 403

    if not os.path.exists(full_path):
        return jsonify({'error': 'File not found'}), 404

    try:
        info = get_file_info(full_path)
        return jsonify(info)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("=" * 60)
    print("Flask File Server")
    print("=" * 60)
    print(f"Serving folder: {FOLDER_PATH}")
    print(f"Server starting on: http://0.0.0.0:5000")
    print("\nAccess from other devices using your local IP:")
    print("Example: http://192.168.1.X:5000")
    print("\nTo find your local IP:")
    print("  macOS/Linux: ifconfig | grep 'inet '")
    print("  Windows: ipconfig")
    print("=" * 60)

    # Run server on all network interfaces
    app.run(host='0.0.0.0', port=8000, debug=True)
