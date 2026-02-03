"""
=============================================================================
📋 PYTHON MODULES REFERENCE
=============================================================================
Complete list of Python modules/libraries for Data Analysis
Run each installation command in your terminal
=============================================================================
"""

# ============================================================================
# 🔧 HOW TO INSTALL PACKAGES
# ============================================================================
"""
Method 1: Using pip (most common)
    pip install package_name

Method 2: Using pip with specific version
    pip install package_name==1.2.3

Method 3: Install multiple packages
    pip install package1 package2 package3

Method 4: Install from requirements.txt
    pip install -r requirements.txt

Method 5: Upgrade existing package
    pip install --upgrade package_name
"""


# ============================================================================
# 📦 ESSENTIAL DATA ANALYSIS PACKAGES
# ============================================================================

ESSENTIAL_PACKAGES = """
# Copy and paste in terminal:

pip install numpy
pip install pandas
pip install matplotlib
pip install seaborn
pip install openpyxl
pip install xlrd

# OR install all at once:
pip install numpy pandas matplotlib seaborn openpyxl xlrd
"""


# ============================================================================
# 📦 COMPLETE DATA SCIENCE PACKAGES
# ============================================================================

DATA_SCIENCE_PACKAGES = """
# Copy and paste in terminal:

pip install numpy pandas matplotlib seaborn scipy scikit-learn statsmodels jupyter notebook openpyxl xlrd xlsxwriter
"""


# ============================================================================
# 📦 DATABASE PACKAGES
# ============================================================================

DATABASE_PACKAGES = """
# SQLite - Built into Python (no install needed)

# MySQL
pip install mysql-connector-python

# PostgreSQL
pip install psycopg2-binary

# Universal SQL toolkit
pip install sqlalchemy
"""


# ============================================================================
# 📦 PACKAGE REFERENCE TABLE
# ============================================================================

print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    PYTHON PACKAGES FOR DATA ANALYSIS                          ║
╠══════════════════════════════════════════════════════════════════════════════╣
║ PACKAGE              │ PURPOSE                      │ INSTALL COMMAND        ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║ 📊 DATA MANIPULATION                                                          ║
║ ────────────────────────────────────────────────────────────────────────────  ║
║ numpy               │ Numerical computing           │ pip install numpy       ║
║ pandas              │ Data manipulation             │ pip install pandas      ║
║ scipy               │ Scientific computing          │ pip install scipy       ║
║                                                                               ║
║ 📈 DATA VISUALIZATION                                                         ║
║ ────────────────────────────────────────────────────────────────────────────  ║
║ matplotlib          │ Basic plotting                │ pip install matplotlib  ║
║ seaborn             │ Statistical visualization     │ pip install seaborn     ║
║ plotly              │ Interactive charts            │ pip install plotly      ║
║ bokeh               │ Interactive web charts        │ pip install bokeh       ║
║                                                                               ║
║ 📁 FILE HANDLING                                                              ║
║ ────────────────────────────────────────────────────────────────────────────  ║
║ openpyxl            │ Excel .xlsx files             │ pip install openpyxl    ║
║ xlrd                │ Excel .xls files (old)        │ pip install xlrd        ║
║ xlsxwriter          │ Create Excel files            │ pip install xlsxwriter  ║
║ python-docx         │ Word documents                │ pip install python-docx ║
║ PyPDF2              │ PDF files                     │ pip install PyPDF2      ║
║                                                                               ║
║ 🗄️ DATABASES                                                                  ║
║ ────────────────────────────────────────────────────────────────────────────  ║
║ sqlite3             │ SQLite (built-in)             │ No install needed       ║
║ mysql-connector     │ MySQL database                │ pip install mysql-connector-python  ║
║ psycopg2-binary     │ PostgreSQL database           │ pip install psycopg2-binary         ║
║ sqlalchemy          │ SQL toolkit (all DBs)         │ pip install sqlalchemy  ║
║                                                                               ║
║ 🤖 MACHINE LEARNING                                                           ║
║ ────────────────────────────────────────────────────────────────────────────  ║
║ scikit-learn        │ ML algorithms                 │ pip install scikit-learn║
║ statsmodels         │ Statistical models            │ pip install statsmodels ║
║ xgboost             │ Gradient boosting             │ pip install xgboost     ║
║                                                                               ║
║ 🌐 WEB SCRAPING                                                               ║
║ ────────────────────────────────────────────────────────────────────────────  ║
║ requests            │ HTTP requests                 │ pip install requests    ║
║ beautifulsoup4      │ HTML parsing                  │ pip install beautifulsoup4 ║
║ selenium            │ Browser automation            │ pip install selenium    ║
║                                                                               ║
║ 📓 DEVELOPMENT TOOLS                                                          ║
║ ────────────────────────────────────────────────────────────────────────────  ║
║ jupyter             │ Jupyter notebooks             │ pip install jupyter     ║
║ notebook            │ Classic notebook              │ pip install notebook    ║
║ jupyterlab          │ Advanced notebook UI          │ pip install jupyterlab  ║
║ ipython             │ Interactive Python            │ pip install ipython     ║
║                                                                               ║
╚══════════════════════════════════════════════════════════════════════════════╝
""")


# ============================================================================
# 📦 QUICK INSTALL SCRIPTS
# ============================================================================

print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                         QUICK INSTALL COMMANDS                                ║
╠══════════════════════════════════════════════════════════════════════════════╣

🔰 BEGINNER (Essential):
────────────────────────
pip install numpy pandas matplotlib seaborn openpyxl jupyter


🔰 INTERMEDIATE (Data Science):
───────────────────────────────
pip install numpy pandas matplotlib seaborn scipy scikit-learn statsmodels openpyxl xlrd jupyter notebook


🔰 ADVANCED (Full Stack Data):
──────────────────────────────
pip install numpy pandas matplotlib seaborn scipy scikit-learn statsmodels xgboost openpyxl xlrd xlsxwriter sqlalchemy mysql-connector-python psycopg2-binary requests beautifulsoup4 jupyter notebook jupyterlab plotly bokeh


╚══════════════════════════════════════════════════════════════════════════════╝
""")


# ============================================================================
# 📦 CREATE requirements.txt
# ============================================================================

requirements_content = """# Data Analysis Requirements
# Install with: pip install -r requirements.txt

# Core Data Analysis
numpy>=1.24.0
pandas>=2.0.0
scipy>=1.10.0

# Visualization
matplotlib>=3.7.0
seaborn>=0.12.0
plotly>=5.14.0

# Excel Support
openpyxl>=3.1.0
xlrd>=2.0.0

# Database
sqlalchemy>=2.0.0

# Statistics & ML
scikit-learn>=1.2.0
statsmodels>=0.14.0

# Jupyter
jupyter>=1.0.0
notebook>=6.5.0

# Web Scraping (optional)
requests>=2.28.0
beautifulsoup4>=4.12.0
"""

# Save requirements.txt
with open('requirements.txt', 'w') as f:
    f.write(requirements_content)

print("✅ Created: requirements.txt")
print("   Install all packages: pip install -r requirements.txt")


# ============================================================================
# 📦 VERIFY INSTALLATIONS
# ============================================================================

print("\n" + "="*60)
print("🔍 CHECKING YOUR INSTALLED PACKAGES...")
print("="*60)

packages_to_check = [
    ('numpy', 'np'),
    ('pandas', 'pd'),
    ('matplotlib', 'plt'),
    ('seaborn', 'sns'),
    ('scipy', 'scipy'),
    ('sklearn', 'sklearn'),
    ('openpyxl', 'openpyxl'),
    ('sqlalchemy', 'sqlalchemy'),
]

for package, alias in packages_to_check:
    try:
        module = __import__(package)
        version = getattr(module, '__version__', 'installed')
        print(f"✅ {package}: {version}")
    except ImportError:
        print(f"❌ {package}: NOT INSTALLED")
        print(f"   → Install with: pip install {package}")


# ============================================================================
# 📦 IMPORT EXAMPLES
# ============================================================================

print("""

╔══════════════════════════════════════════════════════════════════════════════╗
║                         HOW TO IMPORT PACKAGES                                ║
╠══════════════════════════════════════════════════════════════════════════════╣

# Standard imports for Data Analysis:

import numpy as np                    # Numerical computing
import pandas as pd                   # Data manipulation
import matplotlib.pyplot as plt       # Plotting
import seaborn as sns                 # Statistical visualization

# For Excel files:
import openpyxl                       # Read/write Excel

# For databases:
import sqlite3                        # SQLite (built-in)
from sqlalchemy import create_engine  # Universal DB connector

# For statistics:
from scipy import stats               # Statistical functions
from sklearn import preprocessing     # Data preprocessing

# For machine learning:
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

╚══════════════════════════════════════════════════════════════════════════════╝
""")
