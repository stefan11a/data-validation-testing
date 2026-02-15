import unittest
from src.mapping import load_excel_file, load_json_mapping
from src.mapping_tester import (
    validate_file_type,
    validate_no_empty_lines,
    validate_header,
    validate_gtn_employees_in_payrun,
    validate_payrun_employees_in_gtn,
    validate_pay_elements_in_gtn_no_mapping_in_payrun,
    validate_pay_elements_in_payrun_no_mapping_in_gtn,
    validate_gtn_pay_elements_are_numeric_values
)

class TestDataValidation(unittest.TestCase):

    def test_01_invalid_file_type(self):
        filepath = 'test_data/test_01_file_type/GTN.csv'
        
        result = validate_file_type(filepath)

        self.assertFalse(result['is_valid'])
        self.assertNotEqual(result['error'], '')

    def test_02_line_breaks(self):
        gtn_data_frame = load_excel_file('test_data/test_02_line_breaks/GTN.xlsx')
        
        result = validate_no_empty_lines(gtn_data_frame)

        self.assertFalse(result['is_valid'])
        self.assertNotEqual(result['error'], '')


    def test_03_header_change(self):
        gtn_data_frame = load_excel_file('test_data/test_03_header_change/GTN.xlsx')
        
        result = validate_header(gtn_data_frame)

        self.assertFalse(result['is_valid'])
        self.assertNotEqual(result['error'], '')


    def test_04_employees_are_present_payrun(self):
        payrun_data_frame = load_excel_file('test_data/test_04_employees_are_present_payrun/Payrun.xlsx')
        gtn_data_frame = load_excel_file('test_data/test_04_employees_are_present_payrun/GTN.xlsx')
        
        result = validate_gtn_employees_in_payrun(gtn_data_frame, payrun_data_frame)

        self.assertFalse(result['is_valid'])
        self.assertNotEqual(result['error'], '')


    def test_05_employees_are_present_gtn(self):
        gtn_data_frame = load_excel_file('test_data/test_05_employees_are_present_gtn/GTN.xlsx')
        payrun_data_frame = load_excel_file('test_data/test_05_employees_are_present_gtn/Payrun.xlsx')
        
        result = validate_payrun_employees_in_gtn(gtn_data_frame, payrun_data_frame)

        self.assertFalse(result['is_valid'])
        self.assertNotEqual(result['error'], '')

    def test_06_gtn_missing_mapping(self):
        payrun_data_frame = load_excel_file('test_data/test_06_gtn_missing_mapping/Payrun.xlsx')
        gtn_data_frame = load_excel_file('test_data/test_06_gtn_missing_mapping/GTN.xlsx')
        mapping = load_json_mapping('test_data/test_06_gtn_missing_mapping/mapping.json')
        
        result = validate_pay_elements_in_gtn_no_mapping_in_payrun(gtn_data_frame, payrun_data_frame, mapping)

        self.assertFalse(result['is_valid'])
        self.assertNotEqual(result['error'], '')
    
    def test_07_payrun_missing_mapping(self):
        gtn_data_frame = load_excel_file('test_data/test_07_payrun_missing_mapping/GTN.xlsx')
        payrun_data_frame = load_excel_file('test_data/test_07_payrun_missing_mapping/Payrun.xlsx')
        mapping = load_json_mapping('test_data/test_07_payrun_missing_mapping/mapping.json')

        result = validate_pay_elements_in_payrun_no_mapping_in_gtn(gtn_data_frame, payrun_data_frame, mapping)

        self.assertFalse(result['is_valid'])
        self.assertNotEqual(result['error'], '')
    
    def test_08_valid_values(self):
        gtn_data_frame = load_excel_file('test_data/test_08_valid_values/GTN.xlsx')
        
        result = validate_gtn_pay_elements_are_numeric_values(gtn_data_frame)

        self.assertFalse(result['is_valid'])
        self.assertNotEqual(result['error'], '')

    def test_all_valid(self):
        gtn_data_frame = load_excel_file('test_data/test_all_valid/GTN.xlsx')
        payrun_data_frame = load_excel_file('test_data/test_all_valid/Payrun.xlsx')
        mapping = load_json_mapping('test_data/test_all_valid/mapping.json')

        result1 = validate_file_type('test_data/test_all_valid/GTN.xlsx')
        self.assertTrue(result1['is_valid'])

        result2 = validate_no_empty_lines(gtn_data_frame)
        self.assertTrue(result2['is_valid'])

        result3 = validate_header(gtn_data_frame)
        self.assertTrue(result3['is_valid'])

        result4 = validate_gtn_employees_in_payrun(gtn_data_frame, payrun_data_frame, gtn_id_column='employee_id',
    payrun_id_column='Employee ID')
        self.assertTrue(result4['is_valid'])

        result5 = validate_payrun_employees_in_gtn(gtn_data_frame, payrun_data_frame, gtn_id_column="employee_id", payrun_id_column='Employee ID')
        self.assertTrue(result5['is_valid'])

        result6 = validate_pay_elements_in_gtn_no_mapping_in_payrun(gtn_data_frame, payrun_data_frame, mapping)
        self.assertTrue(result6['is_valid']) # still fails

        result7 = validate_pay_elements_in_payrun_no_mapping_in_gtn(gtn_data_frame, payrun_data_frame, mapping)
        self.assertTrue(result7['is_valid']) # still fails

        result8 = validate_gtn_pay_elements_are_numeric_values(gtn_data_frame)
        self.assertTrue(result8['is_valid'])
        

if __name__ == "__main__":
    unittest.main()