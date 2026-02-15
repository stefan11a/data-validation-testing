import pandas as pd
import numpy as np
import os

from .mapping import get_gtn_pay_elements, get_payrun_pay_elements


def validate_file_type(filepath):
    if filepath.endswith('.xlsx') or filepath.endswith('.xls'):
        return {'is_valid': True, 'error': ''}
    else:
        return {'is_valid': False, 'error': 'Invalid file type. Expected .xlsx or .xls'}

def validate_no_empty_lines(data_frame):
    for index, row in data_frame.iterrows():
        if row.isnull().all():
            return {'is_valid': False, 'error': "GTN file contains empty rows"}
        
    return {'is_valid': True, 'error': ''}

def validate_header(data_frame):
    first_data_row = data_frame.iloc[0]
    
    pay_elements = first_data_row[4:15]
    
    text_count = 0
    for value in pay_elements:
        if not isinstance(value, (int, float, np.integer, np.floating)):
            text_count += 1
    
    if text_count > len(pay_elements) * 0.5:
        return {
            'is_valid': False,
            'error': 'GTN file has multiple header rows'
        }
    else:
        return {
            'is_valid': True,
            'error': ''
        }

def validate_gtn_employees_in_payrun(gtn_data_frame, payrun_data_frame, gtn_id_column="employee_id", payrun_id_column='Employee ID'):
    gtn_id_list = []
    payrun_id_list = []
    
    for gtn_id in gtn_data_frame[gtn_id_column]:
        if pd.notna(gtn_id):
            gtn_id_list.append(gtn_id)
    
    if isinstance(payrun_id_column, int):
        for payrun_id in payrun_data_frame.iloc[:, payrun_id_column]:
            if pd.notna(payrun_id):
                payrun_id_list.append(payrun_id)

    else:
        for payrun_id in payrun_data_frame[payrun_id_column]: 
            if pd.notna(payrun_id):
                payrun_id_list.append(payrun_id)
        
    for payrun_id in payrun_id_list:
        if payrun_id not in gtn_id_list:
            return {
                'is_valid': False,
                'error': f'Employee {payrun_id} exists in Payrun but missing in GTN'
            }

    return {'is_valid': True, 'error': ''}


def validate_payrun_employees_in_gtn(gtn_data_frame, payrun_data_frame, gtn_id_column="employee_id", payrun_id_column='Employee ID'):
    payrun_id_list = []
    gtn_id_list = []
     
    for gtn_id in gtn_data_frame[gtn_id_column]:
        gtn_id_list.append(gtn_id)

    if isinstance(payrun_id_column, int):
        for payrun_id in payrun_data_frame.iloc[:, payrun_id_column]:
            if pd.notna(payrun_id):
                payrun_id_list.append(payrun_id)
    else:
        for payrun_id in payrun_data_frame[payrun_id_column]:
            if pd.notna(payrun_id):
                payrun_id_list.append(payrun_id)
        
    for gtn_id in gtn_id_list:
        if gtn_id not in payrun_id_list:
            return {
                'is_valid': False,
            'error': f'Employee {gtn_id} exists in GTN but missing in Payrun'
        }

    return {'is_valid': True, 'error': ''}

def validate_pay_elements_in_gtn_no_mapping_in_payrun(gtn_data_frame, payrun_data_frame, mapping):
    gtn_elements = get_gtn_pay_elements(gtn_data_frame)
    payrun_elements = get_payrun_pay_elements(payrun_data_frame)

    for payrun_name, details in mapping['mappings'].items():
        if details['map'] == True:
            gtn_element = details['vendor']

            if gtn_element in gtn_elements:
                if payrun_name not in payrun_elements:
                    return {'is_valid': False, 'error': f'GTN element {gtn_element} maps to {payrun_name}, but {payrun_name} not found in Payrun'}

    return {'is_valid': True, 'error': ''}

def validate_pay_elements_in_payrun_no_mapping_in_gtn(gtn_data_frame, payrun_data_frame, mapping):
    payrun_elements = get_payrun_pay_elements(payrun_data_frame)

    for payrun_element in payrun_elements:
        if payrun_element not in mapping['mappings']:
            return {'is_valid': False, 'error': f'Payrun element {payrun_element} has no mapping in GTN'}

    return {'is_valid': True, 'error': ''}

def validate_gtn_pay_elements_are_numeric_values(gtn_data_frame):
    gtn_elements = get_gtn_pay_elements(gtn_data_frame)

    for column in gtn_elements:
        for value in gtn_data_frame[column]:
            if not isinstance(value, (int, float)):
                return {'is_valid': False, 'error': f"GTN value {value} in column {column} is not numeric type"}
    return {'is_valid': True, 'error': ''}
