# 🫀 Echo Report Analyzer

A sophisticated web application that extracts and analyzes key medical data from echocardiogram reports using Natural Language Processing (NLP) and pattern matching. Built with Flask, this tool presents cardiac measurements in a structured, color-coded dashboard for easy interpretation.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.2-purple.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Table of Contents

- [Features](#features)
- [Demo](#demo)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Data Extraction](#data-extraction)
- [Testing](#testing)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [Disclaimer](#disclaimer)
- [License](#license)

## ✨ Features

### Core Functionality
- **Text Input & File Upload**: Accept echo reports via text paste or file upload (TXT, PDF, DOCX)
- **Intelligent Extraction**: Extract key cardiac measurements using regex patterns and optional spaCy NLP
- **Color-Coded Dashboard**: Visual presentation with green (normal), yellow (borderline), red (abnormal)
- **Comprehensive Analysis**: Extract 20+ cardiac parameters including:
  - Ejection Fraction (EF)
  - Left Ventricle Dimensions (LVIDd, LVIDs)
  - Chamber Sizes (LA, RA, RV)
  - Valve Conditions (Mitral, Aortic, Tricuspid, Pulmonary)
  - Wall Motion Abnormalities
  - Pericardial Effusion
  - Pulmonary Artery Pressure

### User Interface
- **Modern Bootstrap 5 Design**: Clean, responsive interface
- **Mobile-Friendly**: Works on all devices
- **Sample Reports**: 5 pre-loaded sample reports for testing
- **Print/Export**: Print-friendly report format
- **Real-time Processing**: Fast analysis (typically <2 seconds)

### Technical Features
- **Error Handling**: Graceful handling of invalid inputs
- **File Format Support**: TXT, PDF, DOCX (up to 16MB)
- **RESTful API**: JSON endpoints for integration
- **Unit Tests**: Comprehensive test coverage with pytest
- **Production-Ready**: Structured for deployment

## 🎬 Demo

### Input
Paste or upload an echocardiogram report:
```
ECHOCARDIOGRAM REPORT
Left ventricle normal size, good systolic function.
Ejection fraction estimated at 60%.
Left atrium mildly dilated at 4.2 cm.
Mitral valve shows mild regurgitation.
No pericardial effusion.
```

### Output
- **Ejection Fraction**: 60% ✅ (Normal)
- **Left Atrium**: 4.2 cm ⚠️ (Borderline)
- **Mitral Valve**: Mild Regurgitation ⚠️
- **Pericardial Effusion**: None ✅

## 🛠️ Technology Stack

### Backend
- **Python 3.8+**
- **Flask 3.0.0** - Web framework
- **spaCy 3.7.2** - NLP processing (optional)
- **Pandas 2.1.3** - Data manipulation
- **PyPDF2 3.0.1** - PDF text extraction
- **python-docx 1.1.0** - DOCX text extraction

### Frontend
- **HTML5/CSS3**
- **Bootstrap 5.3.2** - UI framework
- **JavaScript (Vanilla)** - Frontend logic
- **Bootstrap Icons** - Icon library

### Testing
- **pytest 7.4.3** - Unit testing framework
- **pytest-flask 1.3.0** - Flask testing utilities

## 📁 Project Structure

```
Echo-Report-Analyzer/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── models/                     # Core extraction logic
│   ├── __init__.py
│   └── extractor.py           # EchoExtractor class with regex patterns
│
├── utils/                      # Utility functions
│   ├── __init__.py
│   └── text_processor.py      # Text cleaning and preprocessing
│
├── templates/                  # HTML templates
│   ├── index.html             # Main page with input forms
│   └── 404.html               # Error page
│
├── static/                     # Static assets
│   ├── css/
│   │   └── style.css          # Custom styles
│   └── js/
│       └── main.js            # Frontend JavaScript
│
├── sample_reports/             # Sample echo reports for testing
│   ├── sample_report_1.txt    # Normal report
│   ├── sample_report_2.txt    # Reduced EF
│   ├── sample_report_3.txt    # Valve disease
│   ├── sample_report_4.txt    # Dilated chambers
│   └── sample_report_5.txt    # Multiple abnormalities
│
└── tests/                      # Unit tests
    ├── __init__.py
    └── test_extractor.py      # Extraction logic tests
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step-by-Step Setup

1. **Clone the repository**
```bash
git clone https://github.com/Vikas8346/Echo-Report-Analyzer.git
cd Echo-Report-Analyzer
```

2. **Create a virtual environment**
```bash
# On Linux/Mac
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Optional: Install spaCy model (for enhanced NLP)**
```bash
python -m spacy download en_core_web_sm
```

5. **Run the application**
```bash
python app.py
```

6. **Open in browser**
```
http://localhost:5000
```

## 💡 Usage

### Web Interface

1. **Navigate to** `http://localhost:5000`
2. **Choose input method**:
   - **Paste Text**: Copy echo report text into the text area
   - **Upload File**: Upload a TXT, PDF, or DOCX file
3. **Click "Analyze Report"**
4. **View Results**: Color-coded cards show extracted measurements
5. **Print/Export**: Use the print button for a hard copy

### Try Sample Reports

Click any of the sample report buttons:
- **Normal**: All values within normal ranges
- **Reduced EF**: EF 40% with chamber dilation
- **Valve Disease**: Severe mitral regurgitation
- **Dilated Chambers**: Hypertensive heart disease
- **Multiple Issues**: Advanced cardiomyopathy

### Command Line (API)

```bash
# Using curl
curl -X POST http://localhost:5000/analyze \
  -F "report_text=Ejection fraction estimated at 60%. Left atrium 3.5 cm."

# Response (JSON)
{
  "ejection_fraction": {
    "value": 60,
    "unit": "%",
    "status": "normal",
    "found": true
  },
  "chambers": {
    "left_atrium": {
      "value": 3.5,
      "unit": "cm",
      "status": "normal",
      "found": true
    }
  },
  ...
}
```

## 🔌 API Endpoints

### `POST /analyze`
Analyze an echo report from text or file.

**Parameters:**
- `report_text` (string, optional): Echo report text
- `file` (file, optional): Upload file (TXT/PDF/DOCX)

**Response:**
```json
{
  "ejection_fraction": {...},
  "lv_dimensions": {...},
  "chambers": {...},
  "valves": {...},
  "wall_motion": {...},
  "pericardial_effusion": {...},
  "pa_pressure": {...},
  "summary": [...]
}
```

### `GET /sample/<sample_id>`
Get a sample echo report.

**Parameters:**
- `sample_id` (integer): Sample number (1-5)

**Response:**
```json
{
  "text": "ECHOCARDIOGRAM REPORT...",
  "sample_id": 1
}
```

### `GET /health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "service": "Echo Report Analyzer"
}
```

## 🔍 Data Extraction

### Supported Parameters

| Parameter | Normal Range | Status Levels |
|-----------|-------------|---------------|
| Ejection Fraction | 55-70% | Normal, Borderline, Mild/Moderate/Severe Reduction |
| LVIDd | 3.9-5.3 cm | Normal, Borderline, Enlarged |
| LVIDs | 2.1-4.0 cm | Normal, Borderline, Enlarged |
| Left Atrium | 2.7-4.0 cm | Normal, Borderline, Enlarged |
| Right Atrium | 2.9-4.5 cm | Normal, Borderline, Enlarged |
| Right Ventricle | 2.0-2.8 cm | Normal, Borderline, Enlarged |
| PA Pressure | <35 mmHg | Normal, Borderline, Elevated |

### Extraction Methods

1. **Regex Patterns**: Multiple patterns for each measurement
2. **Text Normalization**: Standardizes units and terminology
3. **Context Analysis**: Finds relevant context around keywords
4. **Status Classification**: Compares values against normal ranges

### Example Patterns

```python
# Ejection Fraction
"ejection fraction estimated at 60%"
"EF: 55%"
"LVEF = 65%"

# Chamber Sizes
"left atrium dilated at 4.2 cm"
"LA: 3.8 cm"

# Valve Conditions
"mitral valve shows severe regurgitation"
"moderate aortic stenosis"
```

## 🧪 Testing

### Run Unit Tests

```bash
# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run specific test file
pytest tests/test_extractor.py -v

# Run with coverage
pytest tests/ --cov=models --cov=utils
```

### Test Coverage

- ✅ Ejection Fraction extraction (multiple formats)
- ✅ LV Dimensions (LVIDd, LVIDs)
- ✅ Chamber sizes (LA, RA, RV)
- ✅ Valve conditions (all 4 valves)
- ✅ PA Pressure
- ✅ Pericardial Effusion
- ✅ Wall Motion Abnormalities
- ✅ Status indicators
- ✅ Full report analysis

### Manual Testing

1. Load each sample report (1-5)
2. Verify extracted values match report
3. Check color-coding accuracy
4. Test file upload with different formats
5. Verify responsive design on mobile

## 🌐 Deployment

### Local Development
```bash
python app.py
# Runs on http://localhost:5000
```

### Production Deployment

#### Using Gunicorn (Recommended)

1. **Install Gunicorn**
```bash
pip install gunicorn
```

2. **Run with Gunicorn**
```bash
gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
```

#### Docker Deployment

1. **Create Dockerfile**
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

2. **Build and Run**
```bash
docker build -t echo-analyzer .
docker run -p 5000:5000 echo-analyzer
```

#### Environment Variables

```bash
# Set in production
export FLASK_ENV=production
export SECRET_KEY=your-secure-secret-key
export MAX_CONTENT_LENGTH=16777216  # 16MB
```

### Deployment Platforms

- **Heroku**: Add `Procfile` with `web: gunicorn app:app`
- **AWS EC2**: Use Gunicorn with Nginx reverse proxy
- **Google Cloud Run**: Deploy as containerized app
- **DigitalOcean App Platform**: Direct deployment from Git

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork the repository**
2. **Create a feature branch**
```bash
git checkout -b feature/your-feature-name
```

3. **Make your changes**
   - Add new extraction patterns
   - Improve UI/UX
   - Add more tests
   - Fix bugs

4. **Run tests**
```bash
pytest tests/
```

5. **Commit changes**
```bash
git commit -m "Add: your feature description"
```

6. **Push to branch**
```bash
git push origin feature/your-feature-name
```

7. **Open a Pull Request**

### Development Guidelines

- Follow PEP 8 style guide
- Add docstrings to all functions
- Write tests for new features
- Update README for significant changes
- Keep commits atomic and descriptive

## ⚠️ Disclaimer

**IMPORTANT**: This tool is for **educational and informational purposes only**. It should NOT be used as a substitute for professional medical advice, diagnosis, or treatment.

- Always consult qualified healthcare professionals for medical decisions
- This tool may not catch all abnormalities or nuances
- Extraction accuracy depends on report format and quality
- Not FDA approved or clinically validated
- Not intended for clinical decision-making

## 📄 License

This project is licensed under the MIT License.

```
MIT License

Copyright (c) 2025 Echo Report Analyzer

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 📞 Contact & Support

- **Issues**: [GitHub Issues](https://github.com/Vikas8346/Echo-Report-Analyzer/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Vikas8346/Echo-Report-Analyzer/discussions)

## 🙏 Acknowledgments

- Bootstrap team for the excellent UI framework
- Flask community for the robust web framework
- spaCy team for NLP capabilities
- Medical professionals who provided feedback on normal ranges

## 🔮 Future Enhancements

- [ ] Machine learning model for improved accuracy
- [ ] Historical report comparison
- [ ] PDF report generation
- [ ] Multi-language support
- [ ] Database integration for storing reports
- [ ] User authentication system
- [ ] Advanced data visualization with charts
- [ ] Integration with EHR systems via APIs
- [ ] Mobile app (React Native)
- [ ] Real-time collaboration features

---

<div align="center">

**Made with ❤️ for better healthcare**

⭐ Star this repo if you find it helpful!

[Report Bug](https://github.com/Vikas8346/Echo-Report-Analyzer/issues) · [Request Feature](https://github.com/Vikas8346/Echo-Report-Analyzer/issues)

</div>