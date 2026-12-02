"""Check the native report against representative Yale codes, labels and omissions."""
import argparse
import csv
import importlib.util
from pathlib import Path
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('review_checks', ROOT / 'tests/check-review-outputs.py')
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)


def check(work, cp):
    with (ROOT / 'templates/native-importer-template.csv').open(encoding='utf-8-sig', newline='') as f:
        codes, labels = list(csv.reader(f))[:2]
    cases = []
    def case(values, expected=()):
        cases.append((dict(res_uri='/repositories/11/resources/1', hierarchy='1', level='file', title='Synthetic vocabulary check', **values), set(expected)))
    for level in ('collection', 'Collection', 'Series', 'Sub-Series', 'recordgrp', 'Sub-Group'):
        values = dict(res_uri='/repositories/11/resources/1', hierarchy='1', title='Synthetic vocabulary check', level=level)
        cases.append((values, set()))
    cases.append((dict(res_uri='/repositories/11/resources/1', hierarchy='1', title='Synthetic', level='fonds'), {'NAT-SYS-004'}))
    for value in ('Box', 'folder', 'Folder', 'case', 'Case', 'frame', 'oversize_box', 'oversize_folder'):
        case(dict(type_1=value, indicator_1='11 (Oversize)', cont_instance_type='Mixed Materials'))
    case(dict(type_1='Oversize', indicator_1='11 (Oversize)', cont_instance_type='Mixed Materials'), ['NAT-SYS-020'])
    case(dict(type_1='', indicator_1='11', cont_instance_type='Mixed Materials'), ['NAT-STR-020'])
    for value in ('inclusive', 'Inclusive Dates', 'Single', 'Bulk Dates', 'range'):
        case(dict(expression='1960', date_type=value, dates_label='Creation'))
    case(dict(expression='1960', date_type='inclusive', dates_label=''))
    case(dict(expression='1960', date_type='', dates_label='Creation'), ['NAT-SYS-030'])
    case(dict(expression='1960', date_type='Unknown', dates_label='Unknown'), ['NAT-SYS-032', 'NAT-SYS-034'])
    case(dict(expression_2='1960', date_type_2='Unknown', dates_label_2='Unknown'), ['NAT-SYS-033', 'NAT-SYS-035'])
    sheet=work/'vocabularies.csv'
    with sheet.open('w', newline='') as f:
        writer=csv.DictWriter(f,codes); writer.writeheader(); writer.writerow(dict(zip(codes,labels)))
        writer.writerows(values for values, _ in cases)
    output=work/'report.xml';review.transform(cp,'validate-input',sheet,output)
    report=ET.parse(output).getroot()
    assert report.get('vocabulary-version') == 'v3.3.1-yale-test-10262026'
    for row, (_, expected) in enumerate(cases,3):
        actual={e.get('id') for e in report.findall(f"issue[@row='{row}'][@severity='error']")}
        assert actual == expected,(row,expected,actual)
    # Known codes retain server labels and indicators; unsupported types stay in the source EAD.
    source=work/'containers.xml'
    types=['box','oversize_box','oversize_folder','Oversize','Unfamiliar Type','BOX']
    source.write_text('<ead xmlns="urn:isbn:1-931666-22-9"><archdesc level="collection"><did><unittitle>Synthetic</unittitle></did><dsc>'+''.join(f'<c level="file"><did><unittitle>Entry {i}</unittitle><container type="{t}">11 (Oversize)</container></did></c>' for i,t in enumerate(types))+'</dsc></archdesc></ead>')
    output=work/'flat.csv';review.transform(cp,'generate-spreadsheet-from-ead',source,output)
    with output.open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))[1:]
    assert [r['type_1'] for r in rows] == ['Box','oversize_box','oversize_folder','Oversize','','Box']
    assert [r['indicator_1'] for r in rows] == ['11 (Oversize)'] * 4 + ['', '11 (Oversize)']
    report_path=work/'ead-report.xml';review.transform(cp,'validate-input',source,report_path)
    issue=ET.parse(report_path).find("issue[@id='NAT-EAD-006']")
    assert issue is not None and ''.join(issue.itertext()).strip().startswith('1 container has a type')
    assert ET.parse(report_path).find("issue[@id='NAT-EAD-007'][@severity='warning']") is not None
    return len(cases)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saxon-classpath',required=True)
    with tempfile.TemporaryDirectory() as tmp:
        count=check(Path(tmp),parser.parse_args().saxon_classpath)
    print(f'{count} native vocabulary rows and EAD container preservation checks passed.')
