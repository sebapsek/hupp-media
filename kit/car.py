import json
HEAD='<html><head><link rel="stylesheet" href="base.css"><style>%s</style></head><body>%s</body></html>'
CSS='''
.bg-y{background:linear-gradient(180deg,var(--yel1),var(--yel2))}.bg-c{background:var(--cream)}.bg-m{background:#D8F1EA}.bg-b{background:#DCE9F7}.bg-p{background:#FBE1E8}
.num{position:absolute;right:60px;top:60px;font-family:Baloo;font-weight:800;font-size:30px;background:#fff;border-radius:999px;padding:6px 22px;color:var(--navy)}
.k{position:absolute;left:84px;top:110px;font-family:Baloo;font-weight:700;font-size:40px;letter-spacing:2px}
.t{position:absolute;left:84px;right:84px;top:160px;font-size:112px}
.ct{position:absolute;left:84px;right:84px;top:120px;text-align:center;font-size:120px}
.cs{position:absolute;left:110px;right:110px;text-align:center;font-size:44px;font-weight:800;line-height:1.25}
.body{position:absolute;left:84px;right:84px;font-size:46px;font-weight:800;line-height:1.3}
.body ul{list-style:none}.body li{display:flex;gap:22px;margin-bottom:22px;align-items:flex-start}
.body li i{flex:none;width:54px;height:54px;margin-top:4px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-style:normal;font-family:Baloo;font-size:34px}
.big{position:absolute}
.swipe{position:absolute;right:70px;bottom:70px;font-family:Baloo;font-weight:800;font-size:40px;color:var(--navy);background:#fff;border-radius:999px;padding:12px 34px;box-shadow:0 6px 0 #0000001a}
.mintd{color:var(--mintd)}.blue{color:var(--blue)}.pinkd{color:#C2577A}.gold{color:#B57F00}
.c1{background:var(--mint)}.c2{background:var(--blue)}.c3{background:var(--pink)}.c4{background:#E0A30A}
.box{position:absolute;left:84px;right:84px;background:#fff;border-radius:40px;padding:40px 46px;box-shadow:0 8px 0 #1E2A440f}
'''
def page(name,cls,inner):
    open(name,'w').write(HEAD%(CSS,'<div style="position:absolute;inset:0" class="%s"></div>'%cls+inner))
