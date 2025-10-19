"""
Text Processor Module
Handles text cleaning, preprocessing, and normalization for echo reports.
"""

import re
from typing import Optional


class TextProcessor:
    """Process and clean medical text from echo reports."""
    
    def __init__(self):
        """Initialize text processor with common medical abbreviations."""
        self.abbreviations = {
            'ef': 'ejection fraction',
            'lv': 'left ventricle',
            'la': 'left atrium',
            'ra': 'right atrium',
            'rv': 'right ventricle',
            'lvef': 'left ventricular ejection fraction',
            'lvidd': 'left ventricular internal diameter diastole',
            'lvids': 'left ventricular internal diameter systole',
            'mr': 'mitral regurgitation',
            'ar': 'aortic regurgitation',
            'tr': 'tricuspid regurgitation',
            'pr': 'pulmonary regurgitation',
            'as': 'aortic stenosis',
            'ms': 'mitral stenosis',
        }
    
    def clean_text(self, text: str) -> str:
        """
        Clean and normalize input text.
        
        Args:
            text: Raw text from echo report
            
        Returns:
            Cleaned text string
        """
        if not text:
            return ""
        
        # Convert to lowercase for processing
        text = text.lower()
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep periods, commas, colons, and percentages
        text = re.sub(r'[^\w\s.,:;%()/\-]', '', text)
        
        # Normalize common variations
        text = self._normalize_variations(text)
        
        return text.strip()
    
    def _normalize_variations(self, text: str) -> str:
        """Normalize common medical term variations."""
        # Standardize percentage formats
        text = re.sub(r'(\d+)\s*percent', r'\1%', text)
        
        # Standardize measurement units
        text = re.sub(r'centimeters', 'cm', text)
        text = re.sub(r'millimeters', 'mm', text)
        
        # Standardize valve names
        text = re.sub(r'mitral\s+valve', 'mitral valve', text)
        text = re.sub(r'aortic\s+valve', 'aortic valve', text)
        text = re.sub(r'tricuspid\s+valve', 'tricuspid valve', text)
        text = re.sub(r'pulmonary\s+valve', 'pulmonary valve', text)
        
        return text
    
    def extract_sentences(self, text: str) -> list:
        """
        Split text into sentences for easier processing.
        
        Args:
            text: Cleaned text
            
        Returns:
            List of sentences
        """
        # Split on periods followed by space or newline, but not in decimals
        sentences = re.split(r'\.(?=\s|$)', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def find_context(self, text: str, keyword: str, window: int = 50) -> Optional[str]:
        """
        Find context around a keyword in text.
        
        Args:
            text: Text to search
            keyword: Keyword to find
            window: Number of characters to include before and after keyword
            
        Returns:
            Context string or None
        """
        text_lower = text.lower()
        keyword_lower = keyword.lower()
        
        pos = text_lower.find(keyword_lower)
        if pos == -1:
            return None
        
        start = max(0, pos - window)
        end = min(len(text), pos + len(keyword) + window)
        
        return text[start:end]
    
    def standardize_units(self, value: str, unit: str) -> dict:
        """
        Standardize measurement values and units.
        
        Args:
            value: Numeric value as string
            unit: Unit of measurement
            
        Returns:
            Dictionary with standardized value and unit
        """
        try:
            numeric_value = float(re.sub(r'[^\d.]', '', value))
        except (ValueError, AttributeError):
            return {'value': None, 'unit': unit}
        
        # Convert mm to cm for chamber sizes
        if unit.lower() == 'mm':
            numeric_value = numeric_value / 10
            unit = 'cm'
        
        return {'value': numeric_value, 'unit': unit}
    
    def remove_duplicates(self, text: str) -> str:
        """Remove duplicate sentences or phrases."""
        sentences = self.extract_sentences(text)
        unique_sentences = []
        seen = set()
        
        for sentence in sentences:
            normalized = re.sub(r'\s+', ' ', sentence.lower().strip())
            if normalized not in seen:
                seen.add(normalized)
                unique_sentences.append(sentence)
        
        return '. '.join(unique_sentences)
