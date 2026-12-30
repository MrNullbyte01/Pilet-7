import re,csv,os,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R='/home/claude/r6/out/Pilet7_Reconstruction_R6/04_Electronics/'; pcb=open('/home/claude/soulscircuit/pilet/nvme-module/nvme-module.kicad_pcb',encoding='utf8').read()
def blocks(t,key):
    out=[];i=0
    while (i:=t.find('\n\t('+key,i))>=0:
        d=0;j=i+2
        while True:
            c=t[j]
            if c=='"':
                j+=1
                while t[j]!='"': j+=2 if t[j]=='\\' else 1
            elif c=='(':d+=1
            elif c==')':
                d-=1
                if d==0:break
            j+=1
        out.append(t[i:j+1]);i=j
    return out
F={};net={}
for f in blocks(pcb,'footprint '):
    r=re.search(r'"Reference" "([^"]*)"',f)[1];v=re.search(r'"Value" "([^"]*)"',f)[1];fp=re.search(r'footprint "([^"]*)"',f)[1]; P=[]
    for m in re.finditer(r'\(pad "([^"]*)"(.*?)(?=\n\t\t\(pad|\Z)',f,re.S):
        n=re.search(r'\(net \d+ "([^"]*)"\)',m[2]); P.append((m[1],n[1] if n else '(none)'))
    F[r]=(v,fp,P); [net.setdefault(n,set()).add(r+'.'+a) for a,n in P if n!='(none)']
seg=len(re.findall(r'\n\t\(segment',pcb)); via=len(re.findall(r'\n\t\(via',pcb)); zone=len(re.findall(r'\n\t\(zone',pcb))
with open(R+'BOM/BOM_nvme_module_ORIGINAL.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['Reference','Value','Footprint','Origin'])
    for r in sorted(F,key=lambda s:(re.sub(r'\d','',s),int(re.sub(r'\D','',s) or 0))): w.writerow([r,F[r][0],F[r][1],'ORIGINAL: soulscircuit/pilet@5ab5bae'])
one=sorted(n for n,p in net.items() if len(p)==1 and not n.startswith('unconnected'))
with open(R+'Pinouts/NVMe_module_connectors_ORIGINAL.md','w') as f:
    f.write('# NVMe module connectors (read from the original KiCad PCB)\n\nSource: `soulscircuit/pilet`, commit 5ab5bae, `nvme-module/nvme-module.kicad_pcb`. Licence CERN-OHL-P-2.0.\n\n')
    for r in ('J1','J4','J2'):
        f.write(f'## {r}: {F[r][0]}\n\n| Pin | Net |\n|---|---|\n'); [f.write(f'| {a} | {n} |\n') for a,n in F[r][2] if a]; f.write('\n')
    f.write(f'Board statistics: {len(F)} footprints, {len(net)} nets, {seg} track segments, {via} vias, {zone} zones.\n\nNets with a single pad (to review in KiCad 9): {", ".join(one) or "none"}.\n')
print(len(F),len(net),seg,via,zone,one)
B=[('J1','USB_C_Receptacle_PowerOnly_6P','battery module','S21,S22,S23'),('U2','TPS61088','battery module','S1,S21,S22'),('U3','SMBJ40CA TVS','battery module','S22'),('U4','8-pin P-channel MOSFET, part no. not shown','battery module','S21,S22'),('U5','dual bipolar transistor, 6 pins, part no. not shown','battery module','S21,S22'),('C1, C2','22 uF (draft S22: 2.2 nF, 20 uF)','battery module','S21'),('C3','0.1 uF','battery module','S21'),('C4','22 uF','battery module','S21'),('C15','0.1 uF bootstrap','battery module','S21'),('C19','8.2 nF soft start (draft: 3.3 nF)','battery module','S21'),('C24','1.8 nF','battery module','S21'),('C25','100 pF','battery module','S21'),('C26','2.2 uF','battery module','S22'),('R1','2.2 ohm','battery module','S21'),('R2, R3','5.1 k CC pull-down','battery module','S21'),('R22','71D = 536 k (EIA-96)','battery module','S22'),('R23','169 k','battery module','S21'),('R24','51 k','battery module','S21'),('R25','100 k ILIM','battery module','S21'),('R26','28.7 k','battery module','S21'),('R34','47 k','battery module','S21'),('U?','ATtiny412 power MCU','battery module','S24, board text S23'),('U?','TPS259xx eFuse, suffix not readable','battery module','S23'),('Q2','MMBT2222','battery module','S23'),
 ('U3','TLV320AIC3105IRHBR codec','audio module','S25'),('J2','54-00176 3.5 mm jack','audio module','S25'),('R1, R2','2 k I2C pull-ups','audio module','S25'),('-','10-pin 2.54 mm right-angle header, 2 speaker connectors, microphone, SOT-223 regulator','audio module','S26'),
 ('-','ALPS SKRBAGE010 key switches','later 2025 keyboard module (not modelled)','S4'),('-','RP2040, QMK + Vial','later 2025 keyboard module (not modelled)','S4'),('-','USB-C on the docking edge','later 2025 keyboard module (not modelled)','V9 photo'),('-','7-inch IPS 1280x800 DSI, ILI9881C + GT911','display','S1,S3'),('-','Modified Rii mini keyboard, model not stated','keyboard of the photographed device','S28'),('BT1, BT2','3.7 V 8000 mAh 29.6 Wh LiPo','battery','S1,S2,V1'),('-','Raspberry Pi 5','computer','S1,V1')]
with open(R+'BOM/BOM_documented_original_parts.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['Reference (original)','Part / value','Board','Evidence']); w.writerows(B)
def box(ax,x,y,w,h,t,c,ls='-'): ax.add_patch(plt.Rectangle((x,y),w,h,fc=c,ec='k',lw=1,ls=ls)); ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=8.2)
def arr(ax,a,b,t='',c='k',ls='-',o=(0,1.0)): ax.annotate('',b,a,arrowprops=dict(arrowstyle='-|>',color=c,lw=1.4,ls=ls)); ax.text((a[0]+b[0])/2+o[0],(a[1]+b[1])/2+o[1],t,fontsize=7.2,color=c,ha='center')
def elb(ax,pts,t,at,c,ls='-'):
    ax.plot(*zip(*pts[:-1]),c=c,lw=1.4,ls=ls); arr(ax,pts[-2],pts[-1],'',c,ls); ax.text(*at,t,fontsize=7.2,color=c)
f,ax=plt.subplots(figsize=(15,9)); ax.set_xlim(0,150); ax.set_ylim(0,90); ax.axis('off'); G,Y,W='#cfe8d5','#fbe7b5','#f2f2f2'
box(ax,3,66,22,12,'USB-C 5 V in\n(J1, CC 5.1 k)',G);box(ax,3,40,22,16,'2 x LiPo 3.7 V\n8000 mAh 29.6 Wh',G);box(ax,36,66,24,12,'TVS + input filter\n+ P-FET path (U4, U5)',G);box(ax,36,44,24,12,'Charger\n(IC not published)',Y,'--');box(ax,36,24,24,12,'Battery monitor (I2C)\nATtiny412, TPS259xx eFuse',Y);box(ax,72,52,24,14,'Boost U2 TPS61088\n1.204 V x (1+169/51)\n= 5.19 V',G)
box(ax,108,48,34,24,'Raspberry Pi 5\n5 V in: entry point\nnot published',G);box(ax,108,76,34,9,'NVMe module: ORIGINAL KiCad files\n5 V to 3.3 V buck, M.2 M-key',G);box(ax,108,30,34,11,'Display adapter board\n(outline only)',Y);box(ax,108,14,34,11,'7-inch 1280x800 IPS\nILI9881C + GT911',G);box(ax,72,14,28,14,'Audio module\nTLV320AIC3105\njack, mic, 2 speakers',G);box(ax,3,8,48,10,'Keyboard: modified Rii, own battery\n(roller and trackball wiring unknown)',Y)
arr(ax,(25,72),(36,72),'VBUS','r');arr(ax,(48,66),(48,56),'','r','--');arr(ax,(36,50),(25,50),'charge','r','--');elb(ax,[(25,41.5),(66,41.5),(66,55),(72,55)],'BAT',(50,42.2),'r','--');arr(ax,(60,72),(72,63),'USB_POWER','r','--',(3,2.5));arr(ax,(96,59),(108,59),'5.1 V / 5 A','r');elb(ax,[(60,34),(99,34),(99,54),(108,54)],'I2C (pins not published)',(68,34.7),'b','--');arr(ax,(125,72),(125,76),'PCIe x1 FFC (J1)','b','-',(11,-.6));arr(ax,(125,48),(125,41),'MIPI DSI','b','-',(6,-.5));arr(ax,(125,30),(125,25),'40-pin FPC','b','-',(7,-.5));elb(ax,[(100,21),(101.7,21),(101.7,51.5),(108,51.5)],'I2S + I2C',(88,29.3),'b','--');elb(ax,[(51,10),(104.4,10),(104.4,49),(108,49)],'wireless to a USB receiver (inferred)',(60,10.7),'b','--')
ax.text(3,86,'Pilet 7 (Raspberry Pi 5 generation): electronics architecture from published evidence',fontsize=13,weight='bold');ax.text(3,2,'Green = documented or visible in original files.  Yellow = existence documented, details not published.  Solid line = documented link.  Dashed line = link inferred or exact pins unknown.',fontsize=8.5)
f.savefig(R+'Schematics/Block_and_power_diagram.png',dpi=130,bbox_inches='tight');f.savefig(R+'Schematics/Block_and_power_diagram.pdf',bbox_inches='tight')
