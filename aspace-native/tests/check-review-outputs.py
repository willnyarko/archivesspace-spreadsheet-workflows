"""Exercise the CSV review and EAD flattening scenarios with the supplied Saxon classpath."""
import argparse
import csv
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ENTRY = ROOT / 'src/xslt/entrypoints'


def transform(classpath, action, source, output):
    driver = source if action == 'generate-spreadsheet-from-ead' else ENTRY / 'current-file.xml'
    subprocess.run(['java', '-cp', classpath, 'net.sf.saxon.Transform', '-s:' + str(driver),
                    '-xsl:' + str(ENTRY / (action + '.xsl')), '-o:' + str(output),
                    'input-uri=' + source.as_uri()], check=True, timeout=60)


def check_hierarchy(work, classpath, depths, indents):
    with (ROOT / 'templates/native-importer-template.csv').open(encoding='utf-8-sig', newline='') as f:
        codes, labels = list(csv.reader(f))[:2]
    sheet = work / 'review.csv'
    with sheet.open('w', encoding='utf-8', newline='') as f:
        rows = csv.DictWriter(f, codes)
        rows.writeheader()
        rows.writerow(dict(zip(codes, labels)))
        for i, depth in enumerate(depths):
            rows.writerow(dict(hierarchy=depth, level='file', collection_id='Review', title=f'Entry {i}',
                               restrictions_flag='1' if i == 1 else '0'))
    fo, marc = work / 'review.fo', work / 'record.xml'
    transform(classpath, 'generate-pdf', sheet, fo)
    transform(classpath, 'generate-marcxml', sheet, marc)
    titles = [block for block in ET.parse(fo).findall('.//{*}table-cell/{*}block[@start-indent]')
              if ''.join(block.itertext()).strip().startswith('Entry ')]
    assert [block.get('start-indent') for block in titles] == indents
    for i, block in enumerate(titles):
        text = ''.join(block.itertext()).strip()
        assert text.startswith(f'Entry {i}') and ('Restricted' in text) == (i == 1), text
    assert ET.parse(marc).find(".//{*}datafield[@tag='351']") is None, 'No organization note: omit the field instead of inventing a hierarchy level from a count.'


def check_flattening(work, classpath, ead3):
    namespace = 'http://ead3.archivists.org/schema/' if ead3 else 'urn:isbn:1-931666-22-9'

    def single(year):
        if ead3:
            return f'<unitdatestructured unitdatetype="single" label="publication" altrender="circa {year}"><datesingle standarddate="{year}">{year}</datesingle></unitdatestructured>'
        return f'<unitdate type="single" label="publication" normal="{year}">circa {year}</unitdate>'

    source = work / 'source.xml'
    source.write_text(f'<ead xmlns="{namespace}"><archdesc level="collection"><did><unitid>MS 1</unitid>'
                      '<unittitle>Papers</unittitle></did><arrangement><p>Organized into two series.</p></arrangement><dsc>'
                      f'<c level="file"><did><unittitle>Letters</unittitle>{single(1995)}</did>'
                      '<accessrestrict><p>Open for research.</p></accessrestrict></c>'
                      f'<c level="file"><did><unittitle>Copies</unittitle>{single(1990)}{single(1999)}</did>'
                      '<accessrestrict><p>Consult the repository.</p></accessrestrict>'
                      '<accessrestrict><p>Permission required.</p></accessrestrict></c>'
                      '</dsc></archdesc></ead>', encoding='utf-8')
    marc = work / 'ead-marc.xml'
    transform(classpath, 'generate-marcxml', source, marc)
    marc_tree = ET.parse(marc)
    assert marc_tree.findtext(".//{*}datafield[@tag='351']/{*}subfield[@code='a']") == 'Organized into two series.'
    assert marc_tree.find(".//{*}datafield[@tag='351']/{*}subfield[@code='c']") is None
    assert not any('described components' in value for value in marc_tree.getroot().itertext())
    output = work / 'flat.csv'
    transform(classpath, 'generate-spreadsheet-from-ead', source, output)
    with output.open(encoding='utf-8-sig', newline='') as f:
        _, letters, copies = csv.DictReader(f)
    assert [(r['begin'], r['begin_2']) for r in (letters, copies)] == [('1995', ''), ('1990', '1999')]
    assert (letters['date_type'], copies['date_type'], copies['date_type_2']) == ('single', 'single', 'single')
    assert (letters['dates_label'], letters['expression']) == ('publication', 'circa 1995')
    assert letters['n_accessrestrict'] == 'Open for research.'
    assert ' '.join(copies['n_accessrestrict'].split()) == 'Consult the repository. Permission required.'
    assert letters['restrictions_flag'] == copies['restrictions_flag'] == ''
    fo = work / 'source.fo'
    transform(classpath, 'generate-pdf', source, fo)
    display = ' '.join(ET.parse(fo).getroot().itertext())
    assert 'Open for research.' in display and 'Restricted' not in display


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saxon-classpath', required=True)
    cp = parser.parse_args().saxon_classpath
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp).resolve()
        check_hierarchy(work, cp, [2, 3, 2], ['0in', '0.2in', '0in'])
        check_hierarchy(work, cp, [2, 3, 2, 1, 2], ['0in', '0.2in', '0in', '0in', '0.2in'])
        for version3 in (False, True):
            check_flattening(work, cp, version3)
    print('Native hierarchy, date slots, restriction handling and MARC field 351 checks passed.')
