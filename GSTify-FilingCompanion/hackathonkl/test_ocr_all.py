import sys, os
from tools.preprocessing_tool import preprocess
from tools.ocr_tool import extract_text
from tools.parser_tool import parse_fields

folder = r'c:\klh_hack\GSTify-FilingCompanion\hackathonkl\sample_invoices'
with open('debug_output.txt', 'w', encoding='utf-8') as f:
    for filename in os.listdir(folder):
        if filename.endswith('.jpg'):
            p = os.path.join(folder, filename)
            try:
                img = preprocess(p)
                text, conf = extract_text(img)
                res = parse_fields(text)
                if res.get('total_value') is None or res.get('total_value') == 0:
                    f.write(f'FAILED {filename}\n')
                    f.write('--- TEXT ---\n')
                    f.write(text + '\n')
                    f.write('------------\n')
            except Exception as e:
                f.write(f'ERROR on {filename}: {str(e)}\n')
