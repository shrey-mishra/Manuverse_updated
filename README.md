# Manuverse AI - Multi-Agent Data Analysis

A sophisticated data analysis platform featuring a ChatGPT-style dark themed React frontend and a powerful Python multi-agent backend system.

## 🎨 Features

### Frontend (React)
- **ChatGPT-style Dark Theme**: Beautiful dark UI with GitHub-inspired colors
- **Real-time Chat Interface**: Interactive chat with AI agents
- **File Upload**: Drag & drop support for CSV, Excel, and text files
- **Data Preview**: Sidebar showing uploaded file information
- **Chart Visualization**: Dynamic charts using Recharts library
- **Responsive Design**: Works on desktop and mobile devices
- **Markdown Support**: Rich text formatting in chat messages

### Backend (Python Multi-Agent System)
- **File Ingestion Agent**: Handles CSV, Excel, and text file uploads
- **Query Understanding Agent**: Translates natural language queries into structured plans
- **Data Analysis Agent**: Executes pandas operations based on query plans
- **Visualization Agent**: Dynamically generates matplotlib chart code
- **Response Generation Agent**: Formats comprehensive responses with text and visualizations

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Manuverse_Updated_UI
   ```

2. **Install Python dependencies**:
   ```bash
   cd manuverse_ai
   pip install -r requirements.txt
   cd ..
   ```

3. **Install API Bridge dependencies**:
   ```bash
   cd api_bridge
   pip install -r requirements.txt
   cd ..
   ```

4. **Install Frontend dependencies**:
   ```bash
   cd frontend
   npm install
   cd ..
   ```

### Running the Application

#### Option 1: Using the startup scripts

**Windows:**
```bash
start_app.bat
```

**Unix/Linux/Mac:**
```bash
chmod +x start_app.sh
./start_app.sh
```

#### Option 2: Manual startup

1. **Start the Flask API Bridge**:
   ```bash
   cd api_bridge
   python app.py
   ```

2. **Start the React Frontend** (in a new terminal):
   ```bash
   cd frontend
   npm start
   ```

3. **Open your browser** and go to `http://localhost:3000`

## 🏗️ Architecture

```
Manuverse_Updated_UI/
├── manuverse_ai/                 # Original Python backend
│   ├── multi_agent_data_analysis.py
│   ├── requirements.txt
│   └── ...
├── api_bridge/                   # Flask API bridge
│   ├── app.py
│   └── requirements.txt
├── frontend/                     # React frontend
│   ├── src/
│   │   ├── App.js
│   │   ├── components/
│   │   └── ...
│   ├── package.json
│   └── ...
├── start_app.bat                 # Windows startup script
├── start_app.sh                  # Unix startup script
└── README.md
```

### Data Flow
```
User Input → React Frontend → Flask API Bridge → Python Multi-Agent System → Response
```

## 💡 Usage

### Getting Started
1. **Upload a file** using the drag & drop interface in the sidebar
2. **Review the data preview** showing columns and sample rows
3. **Ask questions** about your data in the chat interface
4. **View results** including generated charts and detailed analysis

### Example Queries
- `"What is the total sum of sales?"`
- `"Show me the average revenue by region"`
- `"Count the number of customers"`
- `"Create a histogram of ages"`
- `"Group the data by product category"`
- `"What's the distribution of prices?"`

### Supported File Formats
- **CSV files**: Comma-separated values
- **Excel files**: .xlsx and .xls formats
- **Text files**: Basic text processing
- **Word files**: .doc format

## 🎨 Theme Colors

The UI uses a GitHub-inspired dark theme:

- **Background**: `#0d1117` (main), `#161b22` (sidebar)
- **Text**: `#c9d1d9` (primary), `#7d8590` (secondary)
- **Borders**: `#30363d`
- **Accent**: `#58a6ff` (blue), `#238636` (green)
- **Error**: `#f85149` (red)

## 🔧 Configuration

### API Endpoints
- `POST /api/upload` - Upload files
- `POST /api/analyze` - Send analysis queries
- `GET /api/health` - Health check
- `POST /api/sample-data` - Generate sample data

### Ports
- **Frontend**: `http://localhost:3000`
- **API Bridge**: `http://localhost:5000`

## 🛠️ Development

### Frontend Development
```bash
cd frontend
npm start          # Start development server
npm build          # Build for production
npm test           # Run tests
```

### Backend Development
```bash
cd api_bridge
python app.py      # Start Flask server
```

### Adding New Features
1. **New Chart Types**: Update `ChartDisplay.js` component
2. **New Analysis Types**: Extend the Python agents in `multi_agent_data_analysis.py`
3. **UI Components**: Add new components in `frontend/src/components/`

## 📱 Responsive Design

The interface is fully responsive and works on:
- Desktop (1200px+)
- Tablet (768px - 1199px)
- Mobile (320px - 767px)

## 🔗 Integration

The system integrates:
- **React Frontend**: Modern UI with dark theme
- **Flask API Bridge**: RESTful API endpoints
- **Python Multi-Agent System**: Advanced data analysis
- **Pandas**: Data manipulation and analysis
- **Matplotlib**: Chart generation
- **Recharts**: Frontend chart visualization

## 🐛 Troubleshooting

### Common Issues

1. **Port already in use**:
   - Change ports in `api_bridge/app.py` and `frontend/package.json`
   - Kill existing processes using the ports

2. **Module not found errors**:
   - Ensure all dependencies are installed
   - Check Python path includes the `manuverse_ai` directory

3. **CORS errors**:
   - Ensure the Flask API is running on the correct port
   - Check CORS configuration in `api_bridge/app.py`

### Debug Mode
- Frontend: Check browser console for errors
- Backend: Check Flask server logs
- API Bridge: Check Python console output

## 📄 License

This project is part of the Manuverse AI Multi-Agent Data Analysis system.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the documentation
3. Open an issue on the repository 