#!/bin/bash
# NS1 Temperature Integration - GitHub Setup Script
# Run this script to create and push your repository to GitHub

echo "🚀 NS1 Temperature Integration - GitHub Setup"
echo "=============================================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first."
    exit 1
fi

echo "📝 Step 1: Initializing git repository..."
git init
git add .
git commit -m "Initial commit: NS1 Temperature Sensor integration for Home Assistant"

echo ""
echo "✅ Local repository initialized!"
echo ""
echo "📋 Next Steps:"
echo "=============="
echo ""
echo "1. Create a new repository on GitHub:"
echo "   - Go to: https://github.com/new"
echo "   - Repository name: ns1_temperature"
echo "   - Description: Home Assistant integration for NS1 temperature sensors"
echo "   - Make it Public (required for HACS)"
echo "   - DO NOT initialize with README, .gitignore, or license (we already have them)"
echo ""
echo "2. After creating the repository, run these commands:"
echo ""
echo "   git remote add origin https://github.com/kesnalawrence/ns1_temperature.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "3. Add a release tag (required for HACS):"
echo ""
echo "   git tag -a v1.0.0 -m 'Initial release'"
echo "   git push origin v1.0.0"
echo ""
echo "4. Enable Issues on GitHub:"
echo "   - Go to repository Settings"
echo "   - Check 'Issues' under Features"
echo ""
echo "5. (Optional) Add repository to HACS:"
echo "   - Fork https://github.com/hacs/default"
echo "   - Add your repo to custom_components.json"
echo "   - Submit a PR"
echo ""
echo "🎉 You're all set!"
