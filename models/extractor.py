"""
Echo Report Extractor Module
Extracts key cardiac measurements and findings from echocardiogram reports.
Uses regex patterns and optional spaCy NLP for robust extraction.
"""

import re
from typing import Dict, List, Optional, Any
from utils.text_processor import TextProcessor


class EchoExtractor:
    """Extract cardiac measurements from echo reports."""
    
    def __init__(self, use_nlp: bool = False):
        """
        Initialize the extractor.
        
        Args:
            use_nlp: Whether to use spaCy NLP (requires model installation)
        """
        self.text_processor = TextProcessor()
        self.use_nlp = use_nlp
        self.nlp = None
        
        if use_nlp:
            try:
                import spacy
                self.nlp = spacy.load("en_core_web_sm")
            except (ImportError, OSError):
                print("Warning: spaCy model not available. Using regex only.")
                self.use_nlp = False
        
        # Define normal ranges for parameters
        self.normal_ranges = {
            'ejection_fraction': {'min': 55, 'max': 70, 'unit': '%'},
            'lvidd': {'min': 3.9, 'max': 5.3, 'unit': 'cm'},
            'lvids': {'min': 2.1, 'max': 4.0, 'unit': 'cm'},
            'left_atrium': {'min': 2.7, 'max': 4.0, 'unit': 'cm'},
            'right_atrium': {'min': 2.9, 'max': 4.5, 'unit': 'cm'},
            'right_ventricle': {'min': 2.0, 'max': 2.8, 'unit': 'cm'},
            'pa_pressure': {'min': 0, 'max': 35, 'unit': 'mmHg'},
        }
    
    def analyze_report(self, text: str) -> Dict[str, Any]:
        """
        Main method to analyze echo report and extract all data.
        
        Args:
            text: Raw echo report text
            
        Returns:
            Dictionary with extracted data and analysis
        """
        if not text or len(text.strip()) < 10:
            return {'error': 'Invalid or empty report text'}
        
        # Clean and preprocess text
        cleaned_text = self.text_processor.clean_text(text)
        
        # Extract all parameters
        results = {
            'ejection_fraction': self.extract_ejection_fraction(cleaned_text),
            'lv_dimensions': self.extract_lv_dimensions(cleaned_text),
            'chambers': self.extract_chamber_sizes(cleaned_text),
            'valves': self.extract_valve_conditions(cleaned_text),
            'wall_motion': self.extract_wall_motion(cleaned_text),
            'pericardial_effusion': self.extract_pericardial_effusion(cleaned_text),
            'pa_pressure': self.extract_pa_pressure(cleaned_text),
            'summary': self.generate_summary(cleaned_text),
        }
        
        # Add status indicators
        results = self._add_status_indicators(results)
        
        return results
    
    def extract_ejection_fraction(self, text: str) -> Dict[str, Any]:
        """Extract ejection fraction from text."""
        patterns = [
            r'(?:ejection fraction|ef|lvef)[\s:]+(?:is\s+)?(?:estimated\s+at\s+)?(\d+)\s*%',
            r'ef\s*=\s*(\d+)\s*%',
            r'(\d+)\s*%\s+ejection fraction',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                value = int(match.group(1))
                return {
                    'value': value,
                    'unit': '%',
                    'found': True,
                    'text': match.group(0),
                }
        
        return {'value': None, 'unit': '%', 'found': False}
    
    def extract_lv_dimensions(self, text: str) -> Dict[str, Any]:
        """Extract left ventricle dimensions (LVIDd and LVIDs)."""
        result = {
            'lvidd': {'value': None, 'unit': 'cm', 'found': False},
            'lvids': {'value': None, 'unit': 'cm', 'found': False},
        }
        
        # LVIDd patterns
        lvidd_patterns = [
            r'lvidd[\s:]+(\d+\.?\d*)\s*(cm|mm)',
            r'left ventricular internal diameter[\s\w]*diastole[\s:]+(\d+\.?\d*)\s*(cm|mm)',
            r'lv[\s\w]*diastolic[\s\w]*dimension[\s:]+(\d+\.?\d*)\s*(cm|mm)',
        ]
        
        for pattern in lvidd_patterns:
            match = re.search(pattern, text)
            if match:
                value = float(match.group(1))
                unit = match.group(2)
                if unit.lower() == 'mm':
                    value = value / 10  # Convert to cm
                result['lvidd'] = {
                    'value': value,
                    'unit': 'cm',
                    'found': True,
                }
                break
        
        # LVIDs patterns
        lvids_patterns = [
            r'lvids[\s:]+(\d+\.?\d*)\s*(cm|mm)',
            r'left ventricular internal diameter[\s\w]*systole[\s:]+(\d+\.?\d*)\s*(cm|mm)',
            r'lv[\s\w]*systolic[\s\w]*dimension[\s:]+(\d+\.?\d*)\s*(cm|mm)',
        ]
        
        for pattern in lvids_patterns:
            match = re.search(pattern, text)
            if match:
                value = float(match.group(1))
                unit = match.group(2)
                if unit.lower() == 'mm':
                    value = value / 10  # Convert to cm
                result['lvids'] = {
                    'value': value,
                    'unit': 'cm',
                    'found': True,
                }
                break
        
        return result
    
    def extract_chamber_sizes(self, text: str) -> Dict[str, Any]:
        """Extract chamber sizes (LA, RA, RV)."""
        chambers = {
            'left_atrium': {'value': None, 'unit': 'cm', 'found': False},
            'right_atrium': {'value': None, 'unit': 'cm', 'found': False},
            'right_ventricle': {'value': None, 'unit': 'cm', 'found': False},
        }
        
        # Left Atrium
        la_patterns = [
            r'(?:left atrium|la)(?:\s+is)?(?:\s+mildly|\s+moderately|\s+severely)?\s+(?:dilated|enlarged|normal)?\s*(?:at\s+)?(\d+\.?\d*)\s*(cm|mm)',
            r'la[\s:]+(\d+\.?\d*)\s*(cm|mm)',
            r'left atrial[\s\w]*(?:size|dimension)[\s:]+(\d+\.?\d*)\s*(cm|mm)',
        ]
        
        for pattern in la_patterns:
            match = re.search(pattern, text)
            if match:
                value = float(match.group(1))
                unit = match.group(2)
                if unit.lower() == 'mm':
                    value = value / 10
                chambers['left_atrium'] = {
                    'value': value,
                    'unit': 'cm',
                    'found': True,
                }
                break
        
        # Right Atrium
        ra_patterns = [
            r'(?:right atrium|ra)(?:\s+is)?(?:\s+mildly|\s+moderately|\s+severely)?\s+(?:dilated|enlarged|normal)?\s*(?:at\s+)?(\d+\.?\d*)\s*(cm|mm)',
            r'ra[\s:]+(\d+\.?\d*)\s*(cm|mm)',
        ]
        
        for pattern in ra_patterns:
            match = re.search(pattern, text)
            if match:
                value = float(match.group(1))
                unit = match.group(2)
                if unit.lower() == 'mm':
                    value = value / 10
                chambers['right_atrium'] = {
                    'value': value,
                    'unit': 'cm',
                    'found': True,
                }
                break
        
        # Right Ventricle
        rv_patterns = [
            r'(?:right ventricle|rv)(?:\s+is)?(?:\s+mildly|\s+moderately|\s+severely)?\s+(?:dilated|enlarged|normal)?\s*(?:at\s+)?(\d+\.?\d*)\s*(cm|mm)',
            r'rv[\s:]+(\d+\.?\d*)\s*(cm|mm)',
        ]
        
        for pattern in rv_patterns:
            match = re.search(pattern, text)
            if match:
                value = float(match.group(1))
                unit = match.group(2)
                if unit.lower() == 'mm':
                    value = value / 10
                chambers['right_ventricle'] = {
                    'value': value,
                    'unit': 'cm',
                    'found': True,
                }
                break
        
        return chambers
    
    def extract_valve_conditions(self, text: str) -> Dict[str, Any]:
        """Extract valve conditions and regurgitation/stenosis severity."""
        valves = {
            'mitral': {'regurgitation': None, 'stenosis': None, 'found': False},
            'aortic': {'regurgitation': None, 'stenosis': None, 'found': False},
            'tricuspid': {'regurgitation': None, 'stenosis': None, 'found': False},
            'pulmonary': {'regurgitation': None, 'stenosis': None, 'found': False},
        }
        
        severity_levels = ['trivial', 'trace', 'mild', 'moderate', 'severe']
        
        # Mitral valve
        mitral_patterns = [
            r'mitral valve.*?(trivial|trace|mild|moderate|severe)\s+(regurgitation|stenosis)',
            r'mitral\s+(regurgitation|stenosis).*?(trivial|trace|mild|moderate|severe)',
            r'mr[\s:]+(?:is\s+)?(trivial|trace|mild|moderate|severe)',
        ]
        
        for pattern in mitral_patterns:
            match = re.search(pattern, text)
            if match:
                groups = match.groups()
                severity = next((g for g in groups if g in severity_levels), None)
                condition_type = next((g for g in groups if g in ['regurgitation', 'stenosis']), 'regurgitation')
                
                if severity:
                    valves['mitral'][condition_type] = severity
                    valves['mitral']['found'] = True
                break
        
        # Aortic valve
        aortic_patterns = [
            r'aortic valve.*?(trivial|trace|mild|moderate|severe)\s+(regurgitation|stenosis)',
            r'aortic\s+(regurgitation|stenosis).*?(trivial|trace|mild|moderate|severe)',
            r'ar[\s:]+(?:is\s+)?(trivial|trace|mild|moderate|severe)',
        ]
        
        for pattern in aortic_patterns:
            match = re.search(pattern, text)
            if match:
                groups = match.groups()
                severity = next((g for g in groups if g in severity_levels), None)
                condition_type = next((g for g in groups if g in ['regurgitation', 'stenosis']), 'regurgitation')
                
                if severity:
                    valves['aortic'][condition_type] = severity
                    valves['aortic']['found'] = True
                break
        
        # Tricuspid valve
        tricuspid_patterns = [
            r'tricuspid valve.*?(trivial|trace|mild|moderate|severe)\s+(regurgitation|stenosis)',
            r'tricuspid\s+(regurgitation|stenosis).*?(trivial|trace|mild|moderate|severe)',
            r'tr[\s:]+(?:is\s+)?(trivial|trace|mild|moderate|severe)',
        ]
        
        for pattern in tricuspid_patterns:
            match = re.search(pattern, text)
            if match:
                groups = match.groups()
                severity = next((g for g in groups if g in severity_levels), None)
                condition_type = next((g for g in groups if g in ['regurgitation', 'stenosis']), 'regurgitation')
                
                if severity:
                    valves['tricuspid'][condition_type] = severity
                    valves['tricuspid']['found'] = True
                break
        
        # Pulmonary valve
        pulmonary_patterns = [
            r'pulmonary valve.*?(trivial|trace|mild|moderate|severe)\s+(regurgitation|stenosis)',
            r'pulmonary\s+(regurgitation|stenosis).*?(trivial|trace|mild|moderate|severe)',
            r'pr[\s:]+(?:is\s+)?(trivial|trace|mild|moderate|severe)',
        ]
        
        for pattern in pulmonary_patterns:
            match = re.search(pattern, text)
            if match:
                groups = match.groups()
                severity = next((g for g in groups if g in severity_levels), None)
                condition_type = next((g for g in groups if g in ['regurgitation', 'stenosis']), 'regurgitation')
                
                if severity:
                    valves['pulmonary'][condition_type] = severity
                    valves['pulmonary']['found'] = True
                break
        
        return valves
    
    def extract_wall_motion(self, text: str) -> Dict[str, Any]:
        """Extract wall motion abnormalities."""
        result = {'abnormalities': [], 'found': False}
        
        patterns = [
            r'(hypokinesis|akinesis|dyskinesis)',
            r'wall motion abnormalit(?:y|ies)',
            r'(anterior|inferior|lateral|septal|posterior)\s+wall\s+(hypokinesis|akinesis|dyskinesis)',
        ]
        
        abnormalities = set()
        for pattern in patterns:
            matches = re.finditer(pattern, text)
            for match in matches:
                abnormalities.add(match.group(0))
        
        if abnormalities:
            result['abnormalities'] = list(abnormalities)
            result['found'] = True
        
        # Also check for "normal wall motion"
        if re.search(r'normal wall motion|wall motion is normal', text):
            result['status'] = 'normal'
        elif abnormalities:
            result['status'] = 'abnormal'
        else:
            result['status'] = 'not specified'
        
        return result
    
    def extract_pericardial_effusion(self, text: str) -> Dict[str, Any]:
        """Extract pericardial effusion information."""
        result = {'present': False, 'severity': None, 'found': True}
        
        # Check for presence
        if re.search(r'no\s+pericardial\s+effusion', text):
            result['present'] = False
            result['severity'] = 'none'
        elif re.search(r'pericardial\s+effusion', text):
            result['present'] = True
            
            # Check severity
            if re.search(r'(small|trivial|trace)\s+pericardial\s+effusion', text):
                result['severity'] = 'small'
            elif re.search(r'(moderate)\s+pericardial\s+effusion', text):
                result['severity'] = 'moderate'
            elif re.search(r'(large|severe)\s+pericardial\s+effusion', text):
                result['severity'] = 'large'
            else:
                result['severity'] = 'unspecified'
        else:
            result['found'] = False
        
        return result
    
    def extract_pa_pressure(self, text: str) -> Dict[str, Any]:
        """Extract pulmonary artery pressure."""
        patterns = [
            r'(?:pa|pulmonary artery)\s+pressure[\s:]+(\d+)\s*(?:mmhg|mm hg)?',
            r'(?:rvsp|rv systolic pressure)[\s:]+(\d+)\s*(?:mmhg|mm hg)?',
            r'estimated\s+pa\s+systolic\s+pressure[\s:]+(\d+)\s*(?:mmhg|mm hg)?',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                value = int(match.group(1))
                return {
                    'value': value,
                    'unit': 'mmHg',
                    'found': True,
                }
        
        return {'value': None, 'unit': 'mmHg', 'found': False}
    
    def generate_summary(self, text: str) -> List[str]:
        """Generate key findings summary."""
        summary = []
        
        # Look for common summary phrases
        summary_patterns = [
            r'impression:(.+?)(?:\n\n|conclusion:|$)',
            r'summary:(.+?)(?:\n\n|conclusion:|$)',
            r'conclusion:(.+?)(?:\n\n|$)',
        ]
        
        for pattern in summary_patterns:
            match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
            if match:
                summary_text = match.group(1).strip()
                summary = [s.strip() for s in summary_text.split('.') if s.strip()]
                break
        
        return summary[:5]  # Return up to 5 key findings
    
    def _add_status_indicators(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Add status indicators (normal, borderline, abnormal) to results."""
        
        # Ejection Fraction
        if results['ejection_fraction']['found']:
            ef_value = results['ejection_fraction']['value']
            if ef_value >= 55:
                results['ejection_fraction']['status'] = 'normal'
            elif 50 <= ef_value < 55:
                results['ejection_fraction']['status'] = 'borderline'
            elif 40 <= ef_value < 50:
                results['ejection_fraction']['status'] = 'mild_reduction'
            elif 30 <= ef_value < 40:
                results['ejection_fraction']['status'] = 'moderate_reduction'
            else:
                results['ejection_fraction']['status'] = 'severe_reduction'
        
        # LV Dimensions
        for dim in ['lvidd', 'lvids']:
            if results['lv_dimensions'][dim]['found']:
                value = results['lv_dimensions'][dim]['value']
                ranges = self.normal_ranges.get(dim, {})
                if ranges:
                    if ranges['min'] <= value <= ranges['max']:
                        results['lv_dimensions'][dim]['status'] = 'normal'
                    elif value < ranges['min']:
                        results['lv_dimensions'][dim]['status'] = 'small'
                    elif value <= ranges['max'] * 1.1:
                        results['lv_dimensions'][dim]['status'] = 'borderline'
                    else:
                        results['lv_dimensions'][dim]['status'] = 'enlarged'
        
        # Chambers
        for chamber in ['left_atrium', 'right_atrium', 'right_ventricle']:
            if results['chambers'][chamber]['found']:
                value = results['chambers'][chamber]['value']
                ranges = self.normal_ranges.get(chamber, {})
                if ranges:
                    if ranges['min'] <= value <= ranges['max']:
                        results['chambers'][chamber]['status'] = 'normal'
                    elif value < ranges['min']:
                        results['chambers'][chamber]['status'] = 'small'
                    elif value <= ranges['max'] * 1.1:
                        results['chambers'][chamber]['status'] = 'borderline'
                    else:
                        results['chambers'][chamber]['status'] = 'enlarged'
        
        # Valves
        for valve in results['valves']:
            if results['valves'][valve]['found']:
                has_issues = False
                if results['valves'][valve]['regurgitation'] in ['moderate', 'severe']:
                    results['valves'][valve]['status'] = 'abnormal'
                    has_issues = True
                elif results['valves'][valve]['regurgitation'] in ['mild']:
                    results['valves'][valve]['status'] = 'borderline'
                    has_issues = True
                elif results['valves'][valve]['stenosis'] in ['moderate', 'severe']:
                    results['valves'][valve]['status'] = 'abnormal'
                    has_issues = True
                elif results['valves'][valve]['stenosis'] in ['mild']:
                    results['valves'][valve]['status'] = 'borderline'
                    has_issues = True
                
                if not has_issues:
                    results['valves'][valve]['status'] = 'normal'
        
        # PA Pressure
        if results['pa_pressure']['found']:
            value = results['pa_pressure']['value']
            if value <= 35:
                results['pa_pressure']['status'] = 'normal'
            elif value <= 45:
                results['pa_pressure']['status'] = 'borderline'
            else:
                results['pa_pressure']['status'] = 'elevated'
        
        return results
