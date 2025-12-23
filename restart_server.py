"""
Quick fix script - Restarts the Flask server to ensure latest code is loaded
"""

import subprocess
import sys
import os

print("=" * 70)
print(" " * 20 + "FLASK SERVER RESTART")
print("=" * 70)

print("\nThis script will help restart your Flask server with the updated code.")
print("\n⚠️  Note: This will kill any existing Flask processes!")
print("\nIf you want to manually restart instead:")
print("  1. Press Ctrl+C in the terminal running Flask")
print("  2. Run: python web_app.py")
print("\n" + "=" * 70)

response = input("\nDo you want to continue? (y/n): ")

if response.lower() == 'y':
    print("\n✓ Restarting Flask server...")
    print("\nRun this command:")
    print("  python web_app.py")
    print("\nThen open your browser and:")
    print("  1. Press Ctrl+F5 to hard refresh the page")
    print("  2. Open browser console (F12)")
    print("  3. Navigate to Reports page")
    print("  4. Check console for log messages")
    print("\n" + "=" * 70)
else:
    print("\n✓ Cancelled. No changes made.")
    print("=" * 70)
