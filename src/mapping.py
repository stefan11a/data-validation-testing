import pandas as pd
import json
import os

def load_excel_file(filepath, header=0):
    data_frame = pd.read_excel(filepath, header=header)
    return data_frame

def load_json_mapping(filepath):
    with open(filepath, 'r') as f:
        mapping = json.load(f)
    return mapping

def get_gtn_pay_elements(data_frame):
    columns = data_frame.columns
    elements = columns[4:15]
    return list(elements)
    
def get_payrun_pay_elements(data_frame):
    columns = data_frame.columns
    elements = columns[25:35]
    return list(elements)

def get_employees_from_gtn(data_frame, id_column='employee_id'):
    employees_list = list(data_frame[id_column])
    return employees_list

def get_employees_from_payrun(data_frame, id_column='Employee ID'):
    employees_list = list(data_frame[id_column])
    return employees_list

def get_mapped_elements(mapping):
    gtn_elements = []
    payrun_elements = []

    for payrun_element_name, details in mapping['mappings'].items():
        if details['map']:
            gtn_elements.append(details['vendor'])
            payrun_elements.append(payrun_element_name)

    return gtn_elements, payrun_elements
            