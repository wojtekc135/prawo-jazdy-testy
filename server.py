
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import unquote
import json, mimetypes, os, re, urllib.parse
import openpyxl

ROOT = Path(__file__).resolve().parent
MEDIA = ROOT / "media"
DATA = ROOT / "data" / "questions.json"

class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):
        super().__init__(*args, directory=str(ROOT/"static"), **kwargs)
    def do_GET(self):
        if self.path == "/api/questions":
            self.send_json(json.loads(DATA.read_text(encoding="utf-8"))); return
        if self.path == "/api/topics":
            self.send_json(json.loads((ROOT / "data" / "topics.json").read_text(encoding="utf-8"))); return
        if self.path.startswith("/media/"):
            name=Path(unquote(self.path.split("?",1)[0][7:])).name
            # Match filenames recursively; do not allow directory traversal.
            matches=list(MEDIA.rglob(name)) if name else []
            if not matches:
                self.send_error(404,"Nie znaleziono pliku multimedialnego"); return
            f=matches[0]
            ctype=mimetypes.guess_type(f.name)[0] or "application/octet-stream"
            try:
                data=f.read_bytes()
                self.send_response(200); self.send_header("Content-Type",ctype)
                self.send_header("Content-Length",str(len(data))); self.send_header("Access-Control-Allow-Origin","*")
                self.end_headers(); self.wfile.write(data)
            except OSError: self.send_error(404)
            return
        return super().do_GET()
    def do_POST(self):
        if self.path != "/api/import":
            self.send_error(404); return
        length=int(self.headers.get("Content-Length","0"))
        if length > 100*1024*1024:
            self.send_error(413,"Plik Excel jest większy niż 100 MB"); return
        raw=self.rfile.read(length)
        tmp=ROOT/"imported.xlsx"; tmp.write_bytes(raw)
        try:
            wb=openpyxl.load_workbook(tmp,read_only=True,data_only=True)
            ws=wb["katalog"] if "katalog" in wb.sheetnames else wb[wb.sheetnames[0]]
            headers=[x for x in next(ws.iter_rows(min_row=1,max_row=1,values_only=True))]
            ix={h:i for i,h in enumerate(headers) if h}
            def v(row,key):
                i=ix.get(key)
                x=row[i] if i is not None and i<len(row) else None
                return str(x).strip() if x is not None else ""
            out=[]
            for row in ws.iter_rows(min_row=2,values_only=True):
                q=v(row,"Pytanie"); corr=v(row,"Poprawna odp").upper()
                if not q or corr not in ("T","N","A","B","C"): continue
                out.append({"id":v(row,"Numer pytania") or str(len(out)+1),"number":v(row,"Numer pytania"),
                    "question":q,"A":v(row,"Odpowiedź A"),"B":v(row,"Odpowiedź B"),"C":v(row,"Odpowiedź C"),
                    "correct":corr,"media":v(row,"Media"),"scope":v(row,"Zakres struktury").upper(),
                    "points":v(row,"Liczba punktów"),"licenseCategories":v(row,"Kategorie").split(",") if v(row,"Kategorie") else [],
                    "english":v(row,"Pytanie [EN]"),"german":v(row,"Pytanie [D]"),"ukrainian":v(row,"Pytanie [UA]")})
            DATA.write_text(json.dumps(out,ensure_ascii=False),encoding="utf-8")
            self.send_json({"ok":True,"count":len(out)})
        except Exception as e:
            self.send_json({"ok":False,"error":str(e)},400)
        finally:
            try: tmp.unlink()
            except: pass
    def send_json(self,obj,status=200):
        b=json.dumps(obj,ensure_ascii=False).encode()
        self.send_response(status); self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)

if __name__=="__main__":
    print("Prawotest działa: http://localhost:8000")
    print("Aby zakończyć, naciśnij Ctrl+C.")
    ThreadingHTTPServer(("127.0.0.1",8000),Handler).serve_forever()
