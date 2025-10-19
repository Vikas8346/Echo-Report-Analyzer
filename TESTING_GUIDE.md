# 🧪 Testing Guide - Echo Report Analyzer

## Quick Test Checklist

### ✅ Installation Test
```bash
# 1. Verify Python version
python3 --version  # Should be 3.8+

# 2. Check virtual environment
source venv/bin/activate
which python  # Should point to venv

# 3. Verify dependencies
pip list | grep Flask
pip list | grep spacy
```

### ✅ Application Launch Test
```bash
# Start the application
python app.py

# Expected output:
# * Running on http://127.0.0.1:5000
# * Debug mode: on
```

### ✅ Browser Test
1. Open: `http://localhost:5000`
2. Expected: Homepage loads with blue navigation bar
3. Check: "Echo Report Analyzer" title visible
4. Verify: Text area and file upload tabs present

## Sample Report Testing

### Test 1: Normal Report ✅
```bash
# Click "Normal" button
# Expected Results:
# - EF: 60% (Green/Normal)
# - LA: 3.5 cm (Green/Normal)
# - PA: 28 mmHg (Green/Normal)
# - All valves: Normal
# - No effusion
```

**Verification Steps:**
1. Click "Normal" sample button
2. Wait for text to load in textarea
3. Click "Analyze Report"
4. Verify loading spinner appears
5. Check results display with green badges
6. Confirm EF value is 60%

### Test 2: Reduced EF ⚠️
```bash
# Click "Reduced EF" button
# Expected Results:
# - EF: 40% (Red/Mild Reduction)
# - LA: 4.3 cm (Yellow/Borderline)
# - Wall Motion: Abnormalities present
# - Mitral Valve: Mild regurgitation
```

**Verification Steps:**
1. Click "Reduced EF" sample button
2. Click "Analyze Report"
3. Verify EF card has red border
4. Check status badge shows "Mild Reduction"
5. Confirm wall motion abnormalities listed

### Test 3: Valve Disease 🔴
```bash
# Click "Valve Disease" button
# Expected Results:
# - EF: 65% (Green/Normal)
# - LA: 5.2 cm (Red/Enlarged)
# - Mitral Valve: Severe regurgitation
# - PA: 55 mmHg (Red/Elevated)
```

**Verification Steps:**
1. Click "Valve Disease" sample button
2. Analyze report
3. Check mitral valve shows "Severe Regurgitation" in red
4. Verify PA pressure is elevated (red badge)
5. Confirm LA is marked as enlarged

### Test 4: Dilated Chambers 🟡
```bash
# Click "Dilated Chambers" button
# Expected Results:
# - EF: 58% (Green/Normal)
# - LA: 4.8 cm (Red/Enlarged)
# - Small pericardial effusion
# - Borderline PA pressure
```

### Test 5: Multiple Issues 🔴🔴🔴
```bash
# Click "Multiple Issues" button
# Expected Results:
# - EF: 25% (Red/Severe Reduction)
# - LA: 5.5 cm (Red/Severely Enlarged)
# - Multiple valve problems
# - PA: 68 mmHg (Red/Severely Elevated)
# - Moderate pericardial effusion
```

## Manual Text Input Test

### Test Case 1: Simple Text
```
Paste this into the text area:
---
Ejection fraction estimated at 60%.
Left atrium 3.5 cm.
No pericardial effusion.
PA pressure 30 mmHg.
---

Expected Output:
✓ EF: 60% (Normal)
✓ LA: 3.5 cm (Normal)
✓ No Effusion
✓ PA: 30 mmHg (Normal)
```

### Test Case 2: Abnormal Values
```
Paste this:
---
Reduced systolic function with EF 35%.
Left atrium severely dilated at 5.8 cm.
Severe mitral regurgitation.
PA pressure elevated at 60 mmHg.
Moderate pericardial effusion.
---

Expected Output:
✗ EF: 35% (Moderate Reduction - Red)
✗ LA: 5.8 cm (Enlarged - Red)
✗ Mitral: Severe Regurgitation (Red)
✗ PA: 60 mmHg (Elevated - Red)
⚠️ Pericardial Effusion: Moderate
```

## File Upload Test

### Prepare Test Files

**1. Create test.txt:**
```bash
cat > test.txt << 'EOF'
ECHOCARDIOGRAM REPORT
Ejection fraction: 62%
Left atrium: 3.8 cm
Mitral valve: normal
No pericardial effusion
PA pressure: 32 mmHg
EOF
```

**2. Test Upload:**
1. Click "Upload File" tab
2. Select test.txt
3. Click "Analyze File"
4. Verify results display correctly

## API Testing

### Using curl

**Test 1: Text Analysis**
```bash
curl -X POST http://localhost:5000/analyze \
  -F "report_text=Ejection fraction 60%. Left atrium 3.5 cm." \
  | jq
```

**Expected Response:**
```json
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
  }
}
```

**Test 2: Sample Endpoint**
```bash
curl http://localhost:5000/sample/1 | jq
```

**Test 3: Health Check**
```bash
curl http://localhost:5000/health
# Expected: {"status":"healthy","service":"Echo Report Analyzer"}
```

## Unit Tests

### Run All Tests
```bash
pytest tests/ -v

# Expected output:
# tests/test_extractor.py::TestEjectionFraction::test_ef_standard_format PASSED
# tests/test_extractor.py::TestEjectionFraction::test_ef_abbreviated PASSED
# ... (30+ tests)
# ======================== XX passed in X.XXs ========================
```

### Run Specific Test
```bash
# Test ejection fraction extraction only
pytest tests/test_extractor.py::TestEjectionFraction -v

# Test valve conditions only
pytest tests/test_extractor.py::TestValveConditions -v

# Test with coverage
pytest tests/ --cov=models --cov=utils --cov-report=html
```

### Test Coverage Report
```bash
pytest tests/ --cov=models --cov=utils --cov-report=term-missing

# Expected coverage: >80%
```

## Error Handling Tests

### Test 1: Empty Input
1. Leave text area empty
2. Click "Analyze Report"
3. **Expected**: "Please enter echo report text" warning

### Test 2: Too Short Input
1. Enter "test"
2. Click "Analyze Report"
3. **Expected**: Error message about minimum length

### Test 3: File Too Large
1. Create file > 16MB
2. Try to upload
3. **Expected**: "File too large" error

### Test 4: Invalid File Format
1. Try uploading .exe or .zip file
2. **Expected**: File format validation error

### Test 5: Malformed Text
```
Enter gibberish:
asdfasdfasdfasdfasdf
xyz123xyz123

Expected: Analysis completes but shows "Not found" for most metrics
```

## Performance Tests

### Response Time Test
```bash
# Test with time command
time curl -X POST http://localhost:5000/analyze \
  -F "report_text=$(cat sample_reports/sample_report_1.txt)" \
  > /dev/null

# Expected: < 2 seconds
```

### Load Test (Optional - requires Apache Bench)
```bash
# Install ab (Apache Bench)
# Ubuntu: sudo apt-get install apache2-utils

# Test with 100 requests, 10 concurrent
ab -n 100 -c 10 -p sample_reports/sample_report_1.txt \
   -T "multipart/form-data" \
   http://localhost:5000/analyze

# Expected: No failures, reasonable response times
```

## UI/UX Tests

### Desktop Testing
- [ ] Navigation bar displays correctly
- [ ] Cards are properly aligned
- [ ] Color coding is visible
- [ ] Print button works
- [ ] All sample buttons work
- [ ] Form validation messages appear
- [ ] Loading spinner displays during processing
- [ ] Results scroll into view smoothly

### Mobile Testing (Resize Browser)
- [ ] Responsive design works at 375px width
- [ ] Cards stack vertically on mobile
- [ ] Text is readable
- [ ] Buttons are tappable
- [ ] No horizontal scrolling
- [ ] Navigation collapses properly

### Browser Compatibility
- [ ] Chrome/Chromium
- [ ] Firefox
- [ ] Safari
- [ ] Edge

## Deployment Tests

### Docker Test
```bash
# Build image
docker build -t echo-analyzer .

# Run container
docker run -p 5000:5000 echo-analyzer

# Test
curl http://localhost:5000/health

# Expected: Container runs successfully
```

### Gunicorn Test
```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn --bind 0.0.0.0:5000 --workers 2 app:app

# Test
curl http://localhost:5000/health

# Expected: App runs with multiple workers
```

## Regression Testing Checklist

After any code changes, verify:

- [ ] All 5 sample reports still analyze correctly
- [ ] Unit tests pass (pytest tests/)
- [ ] No console errors in browser
- [ ] File upload still works
- [ ] API endpoints return valid JSON
- [ ] Color coding still accurate
- [ ] Print functionality works
- [ ] Mobile responsive design intact

## Bug Report Template

If you find issues:

```markdown
**Bug Description:**
Clear description of the issue

**Steps to Reproduce:**
1. Go to...
2. Click on...
3. Enter...

**Expected Behavior:**
What should happen

**Actual Behavior:**
What actually happens

**Screenshots:**
(if applicable)

**Environment:**
- OS: [e.g., Ubuntu 24.04]
- Browser: [e.g., Chrome 120]
- Python Version: [e.g., 3.9.7]

**Sample Report:**
(paste the report text that caused the issue)
```

## Success Criteria

✅ **All tests pass if:**
1. Application starts without errors
2. All 5 sample reports analyze correctly
3. Manual text input works
4. File upload (TXT) works
5. Unit tests pass (pytest)
6. API returns valid JSON
7. UI displays results with correct colors
8. No JavaScript console errors
9. Print button generates PDF
10. Mobile view is responsive

## Getting Help

If tests fail:
1. Check QUICKSTART.md for setup issues
2. Review error logs in terminal
3. Check browser console (F12)
4. Verify all dependencies installed
5. Try recreating virtual environment
6. Open GitHub issue with bug report

---

**Happy Testing! 🧪**

Remember: Testing ensures the application works correctly for medical professionals!
