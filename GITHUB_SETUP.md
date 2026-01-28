# GitHub Setup - Quick Start Guide

## Option 1: Using GitHub CLI (Recommended)

If you have GitHub CLI installed:

```bash
cd ns1_temperature
gh repo create ns1_temperature --public --source=. --remote=origin --push
gh release create v1.0.0 --title "Initial Release" --notes "First stable release of NS1 Temperature Sensor integration"
```

## Option 2: Manual Setup

### Step 1: Create Repository on GitHub

1. Go to https://github.com/new
2. Fill in:
   - **Repository name**: `ns1_temperature`
   - **Description**: `Home Assistant integration for NS1 temperature sensors via Mocreo API`
   - **Visibility**: **Public** (required for HACS)
   - **DO NOT** check "Initialize with README" (we have one already)
3. Click "Create repository"

### Step 2: Push Your Code

In your terminal, navigate to the `ns1_temperature` folder and run:

```bash
cd ns1_temperature

# Initialize git
git init
git add .
git commit -m "Initial commit: NS1 Temperature Sensor integration"

# Add remote and push
git remote add origin https://github.com/kesnalawrence/ns1_temperature.git
git branch -M main
git push -u origin main
```

### Step 3: Create First Release (Required for HACS)

```bash
git tag -a v1.0.0 -m "Initial release - v1.0.0"
git push origin v1.0.0
```

Or create via GitHub web interface:
1. Go to your repository
2. Click "Releases" → "Create a new release"
3. Tag: `v1.0.0`
4. Title: `v1.0.0 - Initial Release`
5. Description: Add release notes
6. Click "Publish release"

### Step 4: Enable GitHub Features

1. Go to repository **Settings**
2. Check **Issues** under Features
3. (Optional) Enable **Discussions** for community support

## Adding to HACS (Optional)

To make your integration available in HACS default repository:

1. Ensure your repo has:
   - ✅ Public visibility
   - ✅ At least one release tag (v1.0.0)
   - ✅ hacs.json file (already included)
   - ✅ README.md (already included)

2. Fork https://github.com/hacs/default

3. Add your repository to `custom_components.json`:
   ```json
   {
     "ns1_temperature": {
       "name": "NS1 Temperature Sensor",
       "category": "integration"
     }
   }
   ```

4. Submit a Pull Request

**Note**: While waiting for HACS approval, users can add as custom repository:
- HACS → Integrations → ⋮ → Custom repositories
- URL: `https://github.com/kesnalawrence/ns1_temperature`
- Category: Integration

## Verify Setup

Check that your repository has:
- [x] All code files
- [x] README.md
- [x] LICENSE
- [x] manifest.json with correct URLs
- [x] hacs.json
- [x] At least one release tag

## Need Help?

Run the included setup script for guided setup:
```bash
./setup_github.sh
```

## Repository URL

Your repository will be at:
**https://github.com/kesnalawrence/ns1_temperature**
