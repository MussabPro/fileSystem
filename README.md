# Flask File Server 📁

A modern, network-accessible file browser built with Flask. Browse, search, preview, and download files from your local computer across your local network with a beautiful, responsive web interface.

![File Server](https://img.shields.io/badge/Flask-3.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.7+-green)

## ✨ Features

### Core Functionality
- 🌐 **Network Access** - Access your files from any device on your local network
- 📂 **Folder Browsing** - Navigate through folders with an intuitive interface
- 🔍 **Search** - Quickly find files and folders with real-time search
- 📊 **Multiple Sort Options** - Sort by name, date, size, or type
- 👁️ **File Preview** - Preview images, PDFs, text files, videos, and audio
- ⬇️ **Download** - Download files with a single click
- 📋 **File Details** - View comprehensive file information
- 🍞 **Breadcrumb Navigation** - Easy navigation through folder hierarchy

### User Interface
- 📱 **Responsive Design** - Works seamlessly on desktop, tablet, and mobile
- 🎨 **Modern UI** - Clean, intuitive interface with Font Awesome icons
- 🖼️ **Grid & List Views** - Switch between grid and list layouts
- 🎯 **File Type Icons** - Visual indicators for different file types
- ⌨️ **Keyboard Shortcuts** - Ctrl/Cmd+F for search, ESC to close modals

### Security
- 🔒 **Path Sanitization** - Protection against directory traversal attacks
- 🏠 **Local Network Only** - Designed for local network access
- ✅ **Safe Path Validation** - All paths are validated before access

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## 🚀 Installation

1. **Clone or download this project**
   ```bash
   cd /path/to/FileServer
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install Flask humanize
   ```

## ⚙️ Configuration

1. **Open `main.py`** and find the configuration section at the top:

   ```python
   # ============================================
   # CONFIGURATION - SET YOUR FOLDER PATH HERE
   # ============================================
   FOLDER_PATH = os.path.expanduser("~/Documents")
   ```

2. **Set your desired folder path**:

   **macOS/Linux:**
   ```python
   FOLDER_PATH = "/Users/YourUsername/Documents"
   # or
   FOLDER_PATH = os.path.expanduser("~/Documents")
   ```

   **Windows:**
   ```python
   FOLDER_PATH = "C:/Users/Mussab/Documents"
   # or
   FOLDER_PATH = r"C:\Users\Mussab\Documents"
   ```

   **Important:** Make sure the folder exists, or the server won't start.

## 🏃 Running the Server

1. **Start the server**:
   ```bash
   python main.py
   ```

2. **You'll see output like this**:
   ```
   ============================================================
   Flask File Server
   ============================================================
   Serving folder: /Users/Mussab/Documents
   Server starting on: http://0.0.0.0:5000
   
   Access from other devices using your local IP:
   Example: http://192.168.1.X:5000
   
   To find your local IP:
     macOS/Linux: ifconfig | grep 'inet '
     Windows: ipconfig
   ============================================================
   ```

3. **Find your local IP address**:

   **macOS/Linux:**
   ```bash
   ifconfig | grep "inet "
   # or
   hostname -I
   ```

   **Windows:**
   ```cmd
   ipconfig
   ```

   Look for your IPv4 address (usually starts with 192.168.x.x or 10.0.x.x)

4. **Access the file server**:
   - On the same computer: `http://localhost:5000`
   - From other devices: `http://YOUR_LOCAL_IP:5000`
   - Example: `http://192.168.1.5:5000`

## 🎮 How to Use

### Browsing Files
- Click on folders to navigate into them
- Click on files to download them
- Use breadcrumb navigation at the top to go back

### Searching
- Type in the search bar at the top
- Results filter in real-time
- Press Ctrl/Cmd+F to focus the search bar

### Sorting
- Use the "Sort by" dropdown in the toolbar
- Options: Name, Date, Size, Type (ascending/descending)
- Folders always appear before files

### Viewing Files
- Click the **eye icon** (👁️) to preview supported files
- Supported previews:
  - Images (JPG, PNG, GIF, SVG, etc.)
  - PDFs
  - Text files (TXT, JSON, HTML, CSS, etc.)
  - Videos (MP4, WebM, etc.)
  - Audio (MP3, WAV, etc.)

### File Details
- Click the **info icon** (ℹ️) to see detailed file information
- Shows: Name, Type, Size, Modified date, MIME type

### View Modes
- Click **grid icon** for grid view (card layout)
- Click **list icon** for list view (table layout)

### Keyboard Shortcuts
- `Ctrl/Cmd + F` - Focus search bar
- `Escape` - Close modals

## 🔧 Customization

### Change the Port
In `main.py`, modify the last line:
```python
app.run(host='0.0.0.0', port=5000, debug=True)  # Change 5000 to your desired port
```

### Disable Debug Mode (for production)
```python
app.run(host='0.0.0.0', port=5000, debug=False)
```

### Add File Type Icons
Edit the `get_file_icon()` function in `main.py` to add more file types:
```python
icon_map = {
    '.ext': 'fa-icon-name',
    # Add your custom mappings
}
```

### Customize Colors
Edit the CSS variables in `templates/index.html`:
```css
:root {
    --primary-color: #4a90e2;  /* Change primary color */
    --secondary-color: #f5f7fa; /* Change background */
    /* ... */
}
```

## 🛡️ Security Considerations

### ⚠️ Important Security Notes

1. **Local Network Only**
   - This server is designed for local network use only
   - Do NOT expose it to the public internet without additional security measures

2. **Path Validation**
   - All paths are validated to prevent directory traversal attacks
   - Users cannot access files outside the configured `FOLDER_PATH`

3. **Production Deployment**
   - For production use, consider:
     - Adding authentication (username/password)
     - Using HTTPS with SSL certificates
     - Implementing rate limiting
     - Running behind a reverse proxy (nginx)
     - Setting `debug=False` in `app.run()`

4. **Firewall**
   - Consider configuring your firewall to only allow access from trusted devices
   - On macOS: System Preferences → Security & Privacy → Firewall
   - On Windows: Control Panel → Windows Defender Firewall

## 📱 Mobile Access

The interface is fully responsive and works great on mobile devices:

1. Open your mobile browser
2. Enter `http://YOUR_LOCAL_IP:5000`
3. Make sure your mobile device is on the same WiFi network

## 🐛 Troubleshooting

### Server won't start
- **Check the folder path**: Make sure `FOLDER_PATH` exists
- **Port already in use**: Change the port number or kill the process using port 5000
- **Dependencies missing**: Run `pip install -r requirements.txt`

### Can't access from other devices
- **Firewall blocking**: Check your firewall settings
- **Wrong IP**: Make sure you're using the correct local IP address
- **Different network**: Ensure all devices are on the same WiFi network
- **VPN active**: Some VPNs block local network access

### Files not showing
- **Permission errors**: Check folder permissions
- **Hidden files**: Hidden files are displayed (starting with `.`)
- **Special characters**: Some special characters in filenames might cause issues

### Preview not working
- **Large files**: Very large files might timeout
- **Unsupported format**: Not all file types support preview
- **Browser compatibility**: Try a different browser

## 📂 Project Structure

```
FileServer/
├── main.py              # Flask application (backend)
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── templates/
    └── index.html      # Frontend (HTML/CSS/JavaScript)
```

## 🔄 Future Enhancements (Optional)

Possible features to add:
- File upload functionality
- Folder creation
- File/folder deletion
- Zip download for folders
- User authentication
- Multiple folder configurations
- Drag-and-drop file management
- File sharing links
- Dark mode toggle

## 📄 License

This project is open source and available for personal and educational use.

## 🤝 Contributing

Feel free to fork, modify, and enhance this project for your needs!

## 💡 Tips

1. **Bookmark it**: Save your local IP URL as a bookmark on your devices
2. **Static IP**: Configure a static IP for your computer for consistent access
3. **Wake on LAN**: Enable Wake on LAN to access files remotely when your computer is asleep
4. **Multiple folders**: You can run multiple instances on different ports for different folders

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section
2. Review the server console output for error messages
3. Ensure all prerequisites are met
4. Verify your network configuration

---

**Enjoy your personal file server! 🎉**
