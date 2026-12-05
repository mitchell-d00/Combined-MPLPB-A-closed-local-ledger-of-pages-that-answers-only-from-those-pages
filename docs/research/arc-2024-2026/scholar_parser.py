from html.parser import HTMLParser
from pathlib import Path
import datetime, hashlib, json, re, urllib.request

class ScholarParser(HTMLParser):
    def __init__(self):
        super().__init__();self.rows=[];self.row=None;self.title=False;self.year=False;self.gray=0;self.gray_field=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);classes=a.get('class','').split()
        if tag=='tr' and 'gsc_a_tr' in classes:
            self.row={'title':'','year':'','scholar_detail_url':'','authors':'','publication':''};self.gray=0
        if self.row is not None:
            if tag=='a' and 'gsc_a_at' in classes:
                self.title=True;self.row['scholar_detail_url']='https://scholar.google.com'+a.get('href','')
            if tag=='td' and 'gsc_a_y' in classes:self.year=True
            if tag=='div' and 'gs_gray' in classes:
                self.gray+=1;self.gray_field='authors' if self.gray==1 else 'publication'
    def handle_endtag(self,tag):
        if tag=='a':self.title=False
        if tag=='td':self.year=False
        if tag=='div':self.gray_field=None
        if tag=='tr' and self.row is not None:
            for field in ('title','year'):self.row[field]=self.row[field].strip()
            self.rows.append(self.row);self.row=None
    def handle_data(self,text):
        if self.row is not None:
            if self.title:self.row['title']+=text
            if self.year:self.row['year']+=text
            if self.gray_field:self.row[self.gray_field]+=text

def parse(raw):
    match=re.search(br'charset=([A-Za-z0-9_-]+)',raw[:12000])
    encoding=match[1].decode() if match else 'utf-8'
    p=ScholarParser();p.feed(raw.decode(encoding));return p.rows,encoding

