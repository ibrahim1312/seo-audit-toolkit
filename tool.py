import argparse, json
from html.parser import HTMLParser
from pathlib import Path

class Audit(HTMLParser):
    def __init__(self):
        super().__init__(); self.title=[]; self.in_title=False; self.description=""; self.h1=0; self.missing_alt=0
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="title": self.in_title=True
        if tag=="meta" and (a.get("name") or "").lower()=="description": self.description=a.get("content") or ""
        if tag=="h1": self.h1+=1
        if tag=="img" and "alt" not in a: self.missing_alt+=1
    def handle_endtag(self,tag):
        if tag=="title": self.in_title=False
    def handle_data(self,data):
        if self.in_title: self.title.append(data)

def audit(html):
    p=Audit(); p.feed(html); p.close()
    return {"title":"".join(p.title).strip(),"description":p.description.strip(),"h1_count":p.h1,"images_missing_alt":p.missing_alt}

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("html"); a=p.parse_args()
    print(json.dumps(audit(Path(a.html).read_text(encoding="utf-8")),indent=2))
