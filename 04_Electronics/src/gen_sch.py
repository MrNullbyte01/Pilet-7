"""Transcribes the PUBLISHED part of Soulscircuit's battery-module schematic (S21 site crop + S22 Mastodon draft) to KiCad.
Nothing outside the visible area is invented: nets that leave the picture end in a label CUT_*."""
import uuid,sys
U=lambda: str(uuid.uuid4()); out=[]; root=U()
def sym(name,pins,w,h,ref='U'):
    """pins: (num,name,side,offset,etype)"""
    s=f'(symbol "p7:{name}" (pin_names (offset 0.5)) (in_bom yes) (on_board yes) (property "Reference" "{ref}" (at 0 {h/2+2.54} 0) (effects (font (size 1.27 1.27)))) (property "Value" "{name}" (at 0 {-h/2-2.54} 0) (effects (font (size 1.27 1.27)))) (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide)) (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide)) (symbol "{name}_0_1" (rectangle (start {-w/2} {h/2}) (end {w/2} {-h/2}) (stroke (width 0.254) (type default)) (fill (type background)))) (symbol "{name}_1_1" '
    for n,nm,side,o,e in pins:
        x,a=(-w/2-2.54,0) if side=='L' else (w/2+2.54,180)
        s+=f'(pin {e} line (at {x} {o} {a}) (length 2.54) (name "{nm}" (effects (font (size 1.0 1.0)))) (number "{n}" (effects (font (size 1.0 1.0))))) '
    return s+'))'
two=lambda n,r: sym(n,[('1','1','L',0,'passive'),('2','2','R',0,'passive')],5.08,2.54,r)
LIB={'R':(two('R','R'),{'1':(-5.08,0),'2':(5.08,0)}),'C':(two('C','C'),{'1':(-5.08,0),'2':(5.08,0)}),'TVS':(two('TVS','U'),{'1':(-5.08,0),'2':(5.08,0)})}
def ic(name,L,R,w=17.78):
    h=2.54*(max(len(L),len(R))+1); pins=[];pos={}
    for side,lst in(('L',L),('R',R)):
        for i,(n,nm,e) in enumerate(lst):
            o=h/2-2.54*(i+1); pins.append((n,nm,side,o,e)); pos[n]=((-w/2-2.54) if side=='L' else (w/2+2.54),-o)
    LIB[name]=(sym(name,pins,w,h),pos)
ic('USB_C_PowerOnly_6P',[('S1','SHIELD','passive'),('A12','GND','passive'),('B12','GND','passive')],[('A9','VBUS','power_out'),('B9','VBUS','passive'),('A5','CC1','passive'),('B5','CC2','passive')])
ic('PMOS_8pin_U4',[(str(n),'D','passive') for n in (5,6,7,8)],[('4','G','input'),('3','S','passive'),('2','S','passive'),('1','S','passive')])
ic('DUAL_BJT_U5',[('6','C1','passive'),('5','B2','passive'),('4','E2','passive')],[('1','E1','passive'),('2','B1','passive'),('3','C2','passive')])
ic('TPS61088',[('2','EN','input'),('17','FB','input'),('3','FSW','input'),('13','MODE','input'),('4','SW','passive'),('5','SW','passive'),('6','SW','passive'),('7','SW','passive'),('9','VIN','power_in')],
   [('8','BOOT','passive'),('18','COMP','output'),('19','ILIM','input'),('10','SS','input'),('1','VCC','power_out'),('14','VOUT','power_out'),('15','VOUT','passive'),('16','VOUT','passive'),('20','AGND','power_in'),('21','PGND','power_in')])
LIB['PWR_FLAG']=(sym('PWR_FLAG',[('1','pwr','L',0,'power_out')],2.54,2.54,'#FLG'),{'1':(-3.81,0)})
used=set(); NET={}
def place(lib,ref,val,x,y,nets,src):
    used.add(lib); u=U()
    b=f'(symbol (lib_id "p7:{lib}") (at {x} {y} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid {u}) (property "Reference" "{ref}" (at {x} {y-(4 if lib in("R","C","TVS","PWR_FLAG") else 2.54*8)} 0) (effects (font (size 1.27 1.27)))) (property "Value" "{val}" (at {x} {y+(3.2 if lib in("R","C","TVS","PWR_FLAG") else 2.54*8)} 0) (effects (font (size 1.27 1.27)))) (property "Footprint" "" (at {x} {y} 0) (effects (font (size 1.27 1.27)) hide)) (property "Datasheet" "" (at {x} {y} 0) (effects (font (size 1.27 1.27)) hide)) (property "Evidence" "{src}" (at {x} {y} 0) (effects (font (size 1.27 1.27)) hide))'
    for n in LIB[lib][1]: b+=f' (pin "{n}" (uuid {U()}))'
    b+=f' (instances (project "battery_module_published_fragment" (path "/{root}" (reference "{ref}") (unit 1)))))'; out.append(b)
    for n,(dx,dy) in LIB[lib][1].items():
        t=nets.get(n); px,py=round(x+dx,3),round(y+dy,3)
        if t is None: out.append(f'(no_connect (at {px} {py}) (uuid {U()}))'); continue
        a,j=(180,'right') if dx<0 else (0,'left')
        out.append(f'(global_label "{t}" (shape passive) (at {px} {py} {a}) (fields_autoplaced) (effects (font (size 1.0 1.0)) (justify {j})) (uuid {U()}))'); NET.setdefault(t,[]).append((ref,n))
def text(s,x,y,z=1.6): out.append(f'(text "{s}" (at {x} {y} 0) (effects (font (size {z} {z})) (justify left bottom)) (uuid {U()}))')
g=2.54; G='GND'; S='S21'
place('USB_C_PowerOnly_6P','J1','USB_C_Receptacle_PowerOnly_6P',20*g,20*g,{'S1':'CUT_SHIELD','A12':G,'B12':G,'A9':'USB_POWER','B9':'USB_POWER','A5':'CC1','B5':'CC2'},S)
for i,(l,r,v,a,b,s) in enumerate([('R','R3','5.1k','CC1',G,S),('R','R2','5.1k','CC2',G,S),('TVS','U3','SMBJ40CA','USB_POWER',G,'S22 value'),('R','R1','2.2','USB_POWER','SNUB',S),('C','C4','22uF','SNUB',G,S),('C','C1','22uF','USB_POWER',G,S),('C','C2','22uF','USB_POWER',G,S),('C','C3','0.1uF','USB_POWER',G,S),('R','R34','47k',G,'U4_GATE',S)]):
    place(l,r,v,(12+18*(i%5))*g,(36+6*(i//5))*g,{'1':a,'2':b},s)
place('PMOS_8pin_U4','U4','P-MOSFET (part no. not shown)',44*g,20*g,{**{k:'USB_POWER' for k in '5678'},'4':'U4_GATE','3':'CUT_U4_SOURCE','2':'CUT_U4_SOURCE','1':'CUT_U4_SOURCE'},S)
place('DUAL_BJT_U5','U5','dual BJT (part no. not shown)',68*g,20*g,{'6':'U4_GATE','5':'BASE_1','4':'USB_POWER','1':'CUT_U5_E1','2':'CUT_U5_B1','3':'CUT_U5_C2'},S)
place('TPS61088','U2','TPS61088',100*g,24*g,{'2':'EN','17':'FB','3':'FSW','4':'SW','5':'SW','6':'SW','7':'SW','9':'CUT_BOOST_VIN','8':'BOOT','18':'COMP','19':'ILIM','10':'SS','1':'VCC','14':'TI_VOUT','15':'TI_VOUT','16':'TI_VOUT','20':G,'21':G},S+'+TI pin table')
for i,(l,r,v,a,b,s) in enumerate([('R','R23','169k','TI_VOUT','FB',S),('R','R24','51k',G,'FB',S),('C','C15','0.1uF','SW','BOOT',S),('R','R26','28.7k','COMP','COMP_Z',S),('C','C24','1.8nF','COMP_Z',G,S),('C','C25','100pF','COMP',G,S),('R','R25','100k','ILIM',G,S),('C','C19','8.2nF','SS',G,S),('R','R22','536k (71D)','FSW','SW','S22'),('C','C26','2.2uF','VCC',G,'S22')]):
    place(l,r,v,(12+18*(i%5))*g,(54+6*(i//5))*g,{'1':a,'2':b},s)
place('PWR_FLAG','#FLG1','PWR_FLAG',90*g,40*g,{'1':G},'-'); place('PWR_FLAG','#FLG2','PWR_FLAG',90*g,44*g,{'1':'CUT_BOOST_VIN'},'-')
text('Pilet battery module - PUBLISHED FRAGMENT ONLY (transcription, not the complete original)',12*g,8*g,2.6)
text('Sources: S21 = soulscircuit.com pilet-schematic-5-a.png (later values used), S22 = Mastodon draft 2024-12-04.  CUT_* = net leaves the published picture; its other end is unknown.\\nR22-SW, C26-GND, VOUT=TI_VOUT and SW pins are INFERRED from the TPS61088 pin table printed on the original sheet. MODE left floating as drawn.',12*g,11*g,1.5)
sheet=f'(kicad_sch (version 20230121) (generator p7_transcriber) (uuid {root}) (paper "A3") (title_block (title "Pilet battery module - published fragment") (rev "R4") (company "Original design: Soulscircuit. Transcribed for study.")) (lib_symbols '+' '.join(LIB[k][0] for k in sorted(used))+')\n'+'\n'.join(out)+f'\n(sheet_instances (path "/" (page "1"))))'
d=sys.argv[1]; n=d+'/battery_module_published_fragment'
open(n+'.kicad_sch','w').write(sheet); open(n+'.kicad_pro','w').write('{"meta":{"filename":"battery_module_published_fragment.kicad_pro","version":1},"sheets":[["'+root+'",""]]}')
