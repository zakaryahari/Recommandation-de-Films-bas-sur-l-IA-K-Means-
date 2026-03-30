#!/usr/bin/env python
"""
Movie Recommender Application
AI-Powered Film Recommendation System using K-Means Clustering
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app

if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║   🎬 Movie Recommender - AI-Powered Recommendations 🤖    ║
    ║                                                            ║
    ║   Starting Flask Server...                                ║
    ║   Visit http://localhost:5000                             ║
    ║   Admin: http://localhost:5000/admin/movies               ║
    ╚════════════════════════════════════════════════════════════╝
    """)

    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)
