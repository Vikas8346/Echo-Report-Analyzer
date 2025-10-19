"""
Unit tests for Echo Report Extractor
Tests the extraction logic with various echo report patterns.
"""

import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.extractor import EchoExtractor


@pytest.fixture
def extractor():
    """Create an EchoExtractor instance for testing."""
    return EchoExtractor(use_nlp=False)


class TestEjectionFraction:
    """Test ejection fraction extraction."""
    
    def test_ef_standard_format(self, extractor):
        text = "Ejection fraction estimated at 60%."
        result = extractor.extract_ejection_fraction(text)
        assert result['found'] is True
        assert result['value'] == 60
        assert result['unit'] == '%'
    
    def test_ef_abbreviated(self, extractor):
        text = "EF: 55%"
        result = extractor.extract_ejection_fraction(text)
        assert result['found'] is True
        assert result['value'] == 55
    
    def test_ef_lvef(self, extractor):
        text = "LVEF = 65%"
        result = extractor.extract_ejection_fraction(text)
        assert result['found'] is True
        assert result['value'] == 65
    
    def test_ef_not_found(self, extractor):
        text = "Normal cardiac function."
        result = extractor.extract_ejection_fraction(text)
        assert result['found'] is False
        assert result['value'] is None


class TestLVDimensions:
    """Test left ventricle dimension extraction."""
    
    def test_lvidd_standard(self, extractor):
        text = "LVIDd: 4.8 cm"
        result = extractor.extract_lv_dimensions(text)
        assert result['lvidd']['found'] is True
        assert result['lvidd']['value'] == 4.8
        assert result['lvidd']['unit'] == 'cm'
    
    def test_lvids_standard(self, extractor):
        text = "LVIDs: 3.0 cm"
        result = extractor.extract_lv_dimensions(text)
        assert result['lvids']['found'] is True
        assert result['lvids']['value'] == 3.0
    
    def test_mm_to_cm_conversion(self, extractor):
        text = "LVIDd: 48 mm"
        result = extractor.extract_lv_dimensions(text)
        assert result['lvidd']['found'] is True
        assert result['lvidd']['value'] == 4.8
        assert result['lvidd']['unit'] == 'cm'


class TestChamberSizes:
    """Test chamber size extraction."""
    
    def test_left_atrium(self, extractor):
        text = "Left atrium is mildly dilated at 4.2 cm."
        result = extractor.extract_chamber_sizes(text)
        assert result['left_atrium']['found'] is True
        assert result['left_atrium']['value'] == 4.2
    
    def test_left_atrium_abbreviated(self, extractor):
        text = "LA: 3.8 cm"
        result = extractor.extract_chamber_sizes(text)
        assert result['left_atrium']['found'] is True
        assert result['left_atrium']['value'] == 3.8
    
    def test_right_atrium(self, extractor):
        text = "Right atrium is normal in size at 3.5 cm."
        result = extractor.extract_chamber_sizes(text)
        assert result['right_atrium']['found'] is True
        assert result['right_atrium']['value'] == 3.5
    
    def test_right_ventricle(self, extractor):
        text = "Right ventricle is normal at 2.5 cm."
        result = extractor.extract_chamber_sizes(text)
        assert result['right_ventricle']['found'] is True
        assert result['right_ventricle']['value'] == 2.5


class TestValveConditions:
    """Test valve condition extraction."""
    
    def test_mitral_regurgitation(self, extractor):
        text = "Mitral valve shows mild regurgitation."
        result = extractor.extract_valve_conditions(text)
        assert result['mitral']['found'] is True
        assert result['mitral']['regurgitation'] == 'mild'
    
    def test_severe_mr(self, extractor):
        text = "Severe mitral regurgitation noted."
        result = extractor.extract_valve_conditions(text)
        assert result['mitral']['found'] is True
        assert result['mitral']['regurgitation'] == 'severe'
    
    def test_aortic_stenosis(self, extractor):
        text = "Aortic valve shows moderate stenosis."
        result = extractor.extract_valve_conditions(text)
        assert result['aortic']['found'] is True
        assert result['aortic']['stenosis'] == 'moderate'
    
    def test_tricuspid_regurgitation(self, extractor):
        text = "Tricuspid valve shows moderate regurgitation."
        result = extractor.extract_valve_conditions(text)
        assert result['tricuspid']['found'] is True
        assert result['tricuspid']['regurgitation'] == 'moderate'


class TestPAPressure:
    """Test pulmonary artery pressure extraction."""
    
    def test_pa_pressure_standard(self, extractor):
        text = "PA pressure: 35 mmHg"
        result = extractor.extract_pa_pressure(text)
        assert result['found'] is True
        assert result['value'] == 35
        assert result['unit'] == 'mmHg'
    
    def test_rvsp(self, extractor):
        text = "RVSP: 42 mmHg"
        result = extractor.extract_pa_pressure(text)
        assert result['found'] is True
        assert result['value'] == 42
    
    def test_estimated_pa(self, extractor):
        text = "Estimated PA systolic pressure: 55 mmHg"
        result = extractor.extract_pa_pressure(text)
        assert result['found'] is True
        assert result['value'] == 55


class TestPericardialEffusion:
    """Test pericardial effusion detection."""
    
    def test_no_effusion(self, extractor):
        text = "No pericardial effusion."
        result = extractor.extract_pericardial_effusion(text)
        assert result['found'] is True
        assert result['present'] is False
        assert result['severity'] == 'none'
    
    def test_small_effusion(self, extractor):
        text = "Small pericardial effusion noted."
        result = extractor.extract_pericardial_effusion(text)
        assert result['found'] is True
        assert result['present'] is True
        assert result['severity'] == 'small'
    
    def test_moderate_effusion(self, extractor):
        text = "Moderate pericardial effusion present."
        result = extractor.extract_pericardial_effusion(text)
        assert result['found'] is True
        assert result['present'] is True
        assert result['severity'] == 'moderate'
    
    def test_large_effusion(self, extractor):
        text = "Large pericardial effusion."
        result = extractor.extract_pericardial_effusion(text)
        assert result['found'] is True
        assert result['present'] is True
        assert result['severity'] == 'large'


class TestWallMotion:
    """Test wall motion abnormality detection."""
    
    def test_normal_wall_motion(self, extractor):
        text = "Normal wall motion."
        result = extractor.extract_wall_motion(text)
        assert result['found'] is True
        assert result['status'] == 'normal'
    
    def test_hypokinesis(self, extractor):
        text = "Inferior wall shows hypokinesis."
        result = extractor.extract_wall_motion(text)
        assert result['found'] is True
        assert len(result['abnormalities']) > 0
        assert result['status'] == 'abnormal'
    
    def test_multiple_abnormalities(self, extractor):
        text = "Anterior wall akinesis and lateral wall hypokinesis."
        result = extractor.extract_wall_motion(text)
        assert result['found'] is True
        assert len(result['abnormalities']) >= 2
        assert result['status'] == 'abnormal'


class TestStatusIndicators:
    """Test status indicator logic."""
    
    def test_ef_normal_status(self, extractor):
        text = "Ejection fraction estimated at 60%."
        results = extractor.analyze_report(text)
        assert results['ejection_fraction']['status'] == 'normal'
    
    def test_ef_reduced_status(self, extractor):
        text = "Ejection fraction estimated at 40%."
        results = extractor.analyze_report(text)
        assert results['ejection_fraction']['status'] == 'mild_reduction'
    
    def test_ef_severely_reduced(self, extractor):
        text = "Ejection fraction estimated at 25%."
        results = extractor.analyze_report(text)
        assert results['ejection_fraction']['status'] == 'severe_reduction'
    
    def test_chamber_normal(self, extractor):
        text = "Left atrium is normal at 3.5 cm."
        results = extractor.analyze_report(text)
        assert results['chambers']['left_atrium']['status'] == 'normal'
    
    def test_chamber_enlarged(self, extractor):
        text = "Left atrium is dilated at 5.0 cm."
        results = extractor.analyze_report(text)
        assert results['chambers']['left_atrium']['status'] == 'enlarged'


class TestFullReport:
    """Test full report analysis."""
    
    def test_normal_report(self, extractor):
        text = """
        Left ventricle normal size, good systolic function.
        Ejection fraction estimated at 60%.
        Left atrium normal at 3.5 cm.
        Mitral valve shows normal function.
        No pericardial effusion.
        PA pressure: 28 mmHg.
        """
        results = extractor.analyze_report(text)
        assert 'error' not in results
        assert results['ejection_fraction']['found'] is True
        assert results['ejection_fraction']['value'] == 60
        assert results['chambers']['left_atrium']['found'] is True
    
    def test_abnormal_report(self, extractor):
        text = """
        Reduced systolic function.
        Ejection fraction estimated at 35%.
        Left atrium dilated at 5.2 cm.
        Mitral valve shows severe regurgitation.
        Small pericardial effusion.
        PA pressure: 55 mmHg.
        Inferior wall hypokinesis.
        """
        results = extractor.analyze_report(text)
        assert 'error' not in results
        assert results['ejection_fraction']['value'] == 35
        assert results['ejection_fraction']['status'] == 'moderate_reduction'
        assert results['valves']['mitral']['regurgitation'] == 'severe'
        assert results['pericardial_effusion']['present'] is True


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
