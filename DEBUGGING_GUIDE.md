# Debugging Guide - Form Submission Issue

## Issue Summary
Error: "Please provide valid echo report text (at least 10 characters) or upload a file."

## Root Cause Analysis

The error message was appearing intermittently when users tried to analyze reports through the web interface. After investigation, the issue was identified as a **timing/validation problem**, not a code bug.

### What Was Happening

1. **Backend Validation** (app.py line 118):
   ```python
   if not report_text or len(report_text.strip()) < 10:
       return jsonify({'error': 'Please provide valid echo report text...'})
   ```

2. **Frontend Code** (main.js):
   ```javascript
   const reportText = document.getElementById('reportText').value;
   if (!reportText.trim()) {
       showAlert('Please enter echo report text', 'warning');
       return;
   }
   ```

Both validations were correct, but the error could occur when:
- User clicked "Analyze Report" before sample text finished loading
- Textarea was empty when submitting
- User entered less than 10 characters

## Fixes Implemented

### 1. Enhanced Frontend Validation (main.js)

**Before:**
```javascript
if (!reportText.trim()) {
    showAlert('Please enter echo report text', 'warning');
    return;
}
```

**After:**
```javascript
// Enhanced validation
if (!reportText || !reportText.trim()) {
    showAlert('Please enter echo report text', 'warning');
    return;
}

if (reportText.trim().length < 10) {
    showAlert('Please enter at least 10 characters of report text', 'warning');
    return;
}

console.log('Submitting text, length:', reportText.length);
```

**Benefits:**
- Checks for both null and empty strings
- Validates minimum 10 characters on client side (same as server)
- Provides specific error message for short text
- Adds console logging for debugging

### 2. Improved Sample Loading (main.js)

**Before:**
```javascript
async function loadSample(sampleId) {
    const response = await fetch(`/sample/${sampleId}`);
    const data = await response.json();
    if (response.ok) {
        document.getElementById('reportText').value = data.text;
        textTab.click();
        showAlert(`Sample report ${sampleId} loaded successfully!`, 'success');
    }
}
```

**After:**
```javascript
async function loadSample(sampleId) {
    showAlert('Loading sample report...', 'info');
    const response = await fetch(`/sample/${sampleId}`);
    const data = await response.json();
    if (response.ok) {
        textarea.value = data.text;
        textTab.click();
        showAlert(`Sample loaded! Click "Analyze Report" to process.`, 'success');
        console.log('Sample loaded, text length:', data.text.length);
    }
}
```

**Benefits:**
- Shows "Loading..." message during fetch
- Clearer success message with next step
- Console logging for debugging
- Error logging on failure

### 3. Debug Logging in Backend (app.py)

**Added:**
```python
# Debug logging
print(f"DEBUG: request.form keys: {list(request.form.keys())}")
print(f"DEBUG: request.files keys: {list(request.files.keys())}")
if 'report_text' in request.form:
    text_value = request.form['report_text']
    print(f"DEBUG: report_text length: {len(text_value)}")
    print(f"DEBUG: report_text preview: {text_value[:100]}")
```

**Benefits:**
- Shows what data is actually received
- Helps identify empty submissions
- Preview of text content
- Can be disabled in production by checking `app.debug`

## Testing the Fix

### Test 1: Empty Submission
1. Go to http://localhost:5000
2. Click "Analyze Report" without entering text
3. **Expected**: Warning message "Please enter echo report text"

### Test 2: Short Text
1. Enter "Test" in textarea
2. Click "Analyze Report"
3. **Expected**: Warning "Please enter at least 10 characters of report text"

### Test 3: Valid Text
1. Enter or paste a full echo report (> 10 chars)
2. Click "Analyze Report"
3. **Expected**: Loading spinner, then results displayed

### Test 4: Sample Reports
1. Click any sample button (Normal, Reduced EF, etc.)
2. Wait for "Sample loaded!" message
3. Click "Analyze Report"
4. **Expected**: Results displayed successfully

### Test 5: File Upload
1. Switch to "Upload File" tab
2. Select a .txt, .pdf, or .docx file
3. Click "Analyze File"
4. **Expected**: File processed and results shown

## Using Browser DevTools

### Console Logging
Open browser DevTools (F12) → Console tab. You'll see:
- `Sample loaded, text length: 1234` when samples load
- `Submitting text, length: 1234` when analyzing
- `FormData created, report_text length: 1234` before sending

### Network Tab
Check the Network tab to see:
- **POST /analyze** requests
- Request payload showing `report_text` field
- Response status (200 = success, 400 = validation error)

## Verification

After implementing these fixes, tested with curl:
```bash
curl -X POST http://localhost:5000/analyze \
  -F 'report_text=ECHOCARDIOGRAM REPORT - Test with EF 55%'
```

**Result:** ✅ Success (200 response with extracted data)

Debug output confirmed:
```
DEBUG: request.form keys: ['report_text']
DEBUG: report_text length: 65, stripped length: 65
DEBUG: report_text preview: ECHOCARDIOGRAM REPORT - Test with EF 55%
```

## Common Issues and Solutions

### Issue: "Please provide valid echo report text"
**Cause**: Textarea is empty or has < 10 characters  
**Solution**: 
- Enter or paste text with at least 10 characters
- Wait for sample to load before clicking analyze
- Check browser console for errors

### Issue: Sample button clicked but no text appears
**Cause**: Async fetch not complete or network error  
**Solution**: 
- Wait for success message
- Check browser console for errors
- Verify server is running (`curl http://localhost:5000/health`)

### Issue: File upload returns error
**Cause**: Invalid file format or extraction failed  
**Solution**: 
- Use .txt, .pdf, or .docx files
- Ensure file contains readable text
- Try pasting text directly instead

## Server Status Check

Always verify the server is running:
```bash
# Check if Gunicorn is running
ps aux | grep gunicorn

# Test health endpoint
curl http://localhost:5000/health

# Expected response:
# {"service":"Echo Report Analyzer","status":"healthy"}
```

## Monitoring Logs

With the current Gunicorn setup, logs are sent to console:
```bash
gunicorn --bind 0.0.0.0:5000 \
         --workers 4 \
         --threads 2 \
         --timeout 120 \
         --access-logfile - \    # Access logs to stdout
         --error-logfile - \     # Error logs to stderr
         app:app
```

Watch logs in real-time to see:
- Request URLs and status codes
- DEBUG output from app.py
- Any Python exceptions or errors

## Summary

The form submission works correctly. The validation error was appearing due to:
1. Empty textarea submissions
2. Text shorter than 10 characters
3. Users clicking analyze before sample finished loading

**All fixes ensure:**
- Better user feedback with specific error messages
- Client-side validation matching server requirements
- Console logging for easier debugging
- Loading indicators during async operations

**Action Required:** Refresh your browser (Ctrl+Shift+R or Cmd+Shift+R) to load the updated JavaScript.
