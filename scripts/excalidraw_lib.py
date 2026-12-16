"""Tiny helper to build Excalidraw scenes (flowcharts / block diagrams) in Python.
    from excalidraw_lib import Scene
    s = Scene()
    a = s.box(0, 0, 200, 60, "Process P1", color="blue")       # rectangle with centred text
    b = s.diamond(0, 120, 200, 90, "Safe?", color="yellow")
    c = s.ellipse(0, 260, 160, 60, "End", color="green")
    s.arrow(a, b); s.arrow(b, c, label="yes")                  # bound arrows (straight line between box edges)
    s.text(300, 0, "free text", size=18)
    s.save("/path/name.excalidraw")
Colours: blue green yellow red purple orange grey white.  Coordinates are pixels, y grows downward.
"""
import json, random
COL = {"blue":"#a5d8ff","green":"#b2f2bb","yellow":"#ffec99","red":"#ffc9c9","purple":"#d0bfff","orange":"#ffd8a8","grey":"#dee2e6","white":"#ffffff","none":"transparent"}
class Scene:
    def __init__(self): self.els=[]; self.n=0; self.geo={}
    def _id(self, p): self.n+=1; return f"{p}{self.n}"
    def _base(self, id_, type_, x, y, w, h, **kw):
        d={"id":id_,"type":type_,"x":x,"y":y,"width":w,"height":h,"angle":0,"strokeColor":kw.get("stroke","#1e1e1e"),"backgroundColor":kw.get("bg","transparent"),
           "fillStyle":"solid","strokeWidth":kw.get("sw",2),"strokeStyle":kw.get("style","solid"),"roughness":kw.get("rough",1),"opacity":100,"groupIds":[],"frameId":None,
           "roundness":kw.get("roundness"),"seed":random.randint(1,10**6),"version":1,"versionNonce":random.randint(1,10**6),"isDeleted":False,"boundElements":[],"updated":1,"link":None,"locked":False}
        return d
    def _text_el(self, tid, text, x, y, w, h, size, container=None, align="center"):
        d=self._base(tid,"text",x,y,w,h); d.update({"text":text,"fontSize":size,"fontFamily":2,"textAlign":align,"verticalAlign":"middle","containerId":container,"originalText":text,"lineHeight":1.25,"autoResize":True})
        d["boundElements"]=None; return d
    def _shape(self, kind, x, y, w, h, text, color, size, round_):
        i=self._id("s"); d=self._base(i,kind,x,y,w,h,bg=COL.get(color,color),roundness=round_)
        self.els.append(d); self.geo[i]=(x,y,w,h,kind)
        if text:
            tid=self._id("t"); lines=text.split("\n"); th=size*1.25*len(lines)
            tw=min(w-16, max(len(l) for l in lines)*size*0.58)
            self.els.append(self._text_el(tid,text,x+(w-tw)/2,y+(h-th)/2,tw,th,size,container=i)); d["boundElements"].append({"type":"text","id":tid})
        return i
    def box(self,x,y,w,h,text="",color="blue",size=16): return self._shape("rectangle",x,y,w,h,text,color,size,{"type":3})
    def diamond(self,x,y,w,h,text="",color="yellow",size=15): return self._shape("diamond",x,y,w,h,text,color,size,{"type":2})
    def ellipse(self,x,y,w,h,text="",color="green",size=16): return self._shape("ellipse",x,y,w,h,text,color,size,None)
    def text(self,x,y,text,size=16,align="left"):
        lines=text.split("\n"); w=max(len(l) for l in lines)*size*0.58; h=size*1.25*len(lines)
        self.els.append(self._text_el(self._id("t"),text,x,y,w,h,size,align=align))
    def _edge(self, sid, tx, ty):
        x,y,w,h,k=self.geo[sid]; cx,cy=x+w/2,y+h/2; dx,dy=tx-cx,ty-cy
        if dx==0 and dy==0: return cx,cy
        import math
        if k=="ellipse":
            a,b=w/2,h/2; t=1/math.sqrt((dx/a)**2+(dy/b)**2)
        elif k=="diamond":
            t=1/(abs(dx)/(w/2)+abs(dy)/(h/2))
        else:
            t=min((w/2)/abs(dx) if dx else 1e9,(h/2)/abs(dy) if dy else 1e9)
        return cx+dx*t, cy+dy*t
    def arrow(self,a,b,label="",dashed=False,both=False,via=None,size=14):
        ax,ay,aw,ah,_=self.geo[a]; bx,by,bw,bh,_=self.geo[b]
        pts_mid=[via] if via else []
        first=pts_mid[0] if pts_mid else (bx+bw/2,by+bh/2); last=pts_mid[-1] if pts_mid else (ax+aw/2,ay+ah/2)
        x1,y1=self._edge(a,*first); x2,y2=self._edge(b,*last)
        pts=[(x1,y1)]+pts_mid+[(x2,y2)]
        i=self._id("a"); d=self._base(i,"arrow",x1,y1,abs(x2-x1),abs(y2-y1),style="dashed" if dashed else "solid",roundness={"type":2})
        d.update({"points":[[px-x1,py-y1] for px,py in pts],"startBinding":{"elementId":a,"focus":0,"gap":2},"endBinding":{"elementId":b,"focus":0,"gap":2},
                  "startArrowhead":"arrow" if both else None,"endArrowhead":"arrow","lastCommittedPoint":None})
        self.els.append(d)
        for s in (a,b): next(e for e in self.els if e["id"]==s)["boundElements"].append({"type":"arrow","id":i})
        if label:
            mx,my=(x1+x2)/2,(y1+y2)/2
            if via: mx,my=via
            lw=len(label)*size*0.58
            if abs(y2-y1)<abs(x2-x1): self.text(mx-lw/2,my-size*1.25-10,label,size=size)   # horizontal-ish: label above the line
            else: self.text(mx+10,my-size*0.6,label,size=size)                              # vertical-ish: label to the right
        return i
    def line(self,pts,dashed=False):
        i=self._id("l"); x0,y0=pts[0]; d=self._base(i,"line",x0,y0,1,1,style="dashed" if dashed else "solid")
        d.update({"points":[[x-x0,y-y0] for x,y in pts],"startBinding":None,"endBinding":None,"startArrowhead":None,"endArrowhead":None,"lastCommittedPoint":None}); self.els.append(d)
    def save(self,path): json.dump({"type":"excalidraw","version":2,"source":"os_revision","elements":self.els,"appState":{"viewBackgroundColor":"#ffffff"},"files":{}},open(path,"w"))
