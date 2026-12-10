"""Read native CDC Table1workbooks and explicit interval-survivorship assumptions."""

import io
import math
import re
import xml.etree.ElementTree as ET
import zipfile

NS={'x':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}


def read_table(body,year):
    with zipfile.ZipFile(io.BytesIO(body)) as archive:
        names=[n for n in archive.namelist() if re.fullmatch(r'xl/worksheets/sheet\d+\.xml',n)]
        if len(names)!=1:raise ValueError('CDCTable1must have one native worksheet')
        strings=[]
        if 'xl/sharedStrings.xml' in archive.namelist():
            strings=[''.join(t.text or '' for t in s.findall('.//x:t',NS)) for s in ET.fromstring(archive.read('xl/sharedStrings.xml')).findall('x:si',NS)]
        cells={}
        for cell in ET.fromstring(archive.read(names[0])).findall('.//x:c',NS):
            raw=cell.find('x:v',NS);value=raw.text if raw is not None else None;kind=cell.get('t')
            if kind=='s':value=strings[int(value)]
            elif kind=='inlineStr':value=''.join(t.text or '' for t in cell.findall('.//x:t',NS))
            elif value is not None:
                if kind not in (None,'n'):raise ValueError('Unexpected native table cell type')
                value=float(value)
            cells[cell.attrib['r']]=value
    title=f'Table 1. Life table for the total population: United States, {year}'
    if cells.get('A1')!=title or [cells.get(c+'3') for c in 'BCDEFG']!=['qx','lx','dx','Lx','Tx','ex']:
        raise ValueError('Wrong native table/year/column semantics')
    rows=[]
    for physical in range(4,105):
        label=cells['A'+str(physical)];match=re.fullmatch(r'(\d+)[\u2013-](\d+)',label)
        age=physical-4
        if age<100:
            if not match or (int(match[1]),int(match[2]))!=(age,age+1):raise ValueError('Native age interval differs')
        elif label not in ('100 and over','100 and older'):raise ValueError('Missing open age interval')
        values=[cells.get(c+str(physical)) for c in 'BCDEFG']
        if any(not isinstance(v,(int,float)) or not math.isfinite(v) for v in values):raise ValueError('Missing/invalid life-table value')
        rows.append(dict(period_year=year,age=age,native_age_label=label,qx=values[0],lx=values[1],dx=values[2],Lx=values[3],Tx=values[4],ex=values[5]))
    if rows[0]['lx']!=100000 or rows[-1]['qx']!=1:raise ValueError('Native radix/open interval differs')
    if any(not 0<=r['qx']<=1 or min(r[k] for k in ('lx','Lx','Tx'))<=0 for r in rows):raise ValueError('Invalid native survival table')
    return rows


def survival_factor(age,rows):
    table={r['age']:r for r in rows}
    if not 16<=age<=85 or age in (81,82,83,84):raise ValueError('Unsupported native CPS age code')
    if age==80:
        ratio=sum(table[a]['Lx'] for a in range(82,87))/sum(table[a]['Lx'] for a in range(80,85))
    elif age==85:ratio=table[87]['Tx']/table[85]['Tx']
    else:ratio=table[age+2]['Lx']/table[age]['Lx']
    if not 0<ratio<=1:raise ValueError('Invalid two-year interval survivorship')
    return ratio
