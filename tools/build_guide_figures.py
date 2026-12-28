#!/usr/bin/env python3
"""Build the SVG figures from the CAD views of the assembled Rev 2.1 board.

    uv run --with pillow python tools/build_guide_figures.py

board-top.webp and board-iso.webp come from prepare_board_images.py.
"""
from pathlib import Path
from html import escape
from io import BytesIO
import base64
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/assets/images'
TOP=Image.open(OUT/'board-top.webp').convert('RGBA'); ISO=Image.open(OUT/'board-iso.webp').convert('RGBA')
def data(im,px):
 """Embed an image at the given maximum width."""
 if im.width>px: im=im.resize((round(px),round(im.height*px/im.width)),Image.LANCZOS)
 b=BytesIO();im.save(b,'WEBP',quality=88,method=4);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
INK='#14243b'; BLUE='#245bcc'; TEAL='#087f8c'; AMBER='#a55300'; MUTED='#516176'
# Figure coordinates: 15.73 units per board millimetre. board-top.webp shows FULL at 4 px per unit.
FULL=(-40,-20,1280,1600)
W,H=1200,1525
def P(x,y): return 562.3+15.73*x,107.4-15.73*y
class Figure:
 def __init__(self,title,subtitle,h=1000):
  self.h=h;self.items=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="{h}" viewBox="0 0 1400 {h}" role="img"><title>{escape(title)}</title><desc>{escape(subtitle)}</desc><rect width="1400" height="{h}" fill="#fff"/>']
  self.text(40,54,title,34,bold=True);self.text(40,90,subtitle,20,color=MUTED)
 def text(self,x,y,s,size=23,color=INK,bold=False,anchor='start'):
  self.items.append(f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}" text-anchor="{anchor}">{escape(str(s))}</text>')
 def box(self,x,y,w,h,color='#edf3fc',stroke='none',radius=12):
  self.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}" stroke="{stroke}" stroke-width="3"/>')
 def line(self,x1,y1,x2,y2,color=BLUE,width=3):
  self.items.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{color}" stroke-width="{width}" fill="none"/>')
 def dot(self,x,y,label,color=BLUE,r=17):
  self.items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="white" stroke-width="3"/>');self.text(x,y+6,label,18,'white',True,'middle')
 def ring(self,x,y,r=15,color=BLUE):
  self.items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="white" stroke-width="8"/>')
  self.items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{color}" stroke-width="4"/>')
 def board(self,x,y,w,h,crop=FULL):
  """Draw one area of the top view, fitted and centred in the box."""
  a,b,c,d=crop;k=min(w/c,h/d);x+=(w-c*k)/2;y+=(h-d*k)/2
  im=TOP.crop([round((a+40)*4),round((b+20)*4),round((a+40+c)*4),round((b+20+d)*4)])
  self.image(im,x,y,c*k,d*k)
 def image(self,im,x,y,w,h):
  self.items.append(f'<image x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" href="{data(im,w*2.5)}"/>')
 def whole(self,x,y,k):
  """Draw the whole board with figure unit (0,0) at (x,y) and scale k."""
  self.board(x-40*k,y-20*k,1280*k,1600*k)
 def card(self,x,y,num,title,lines,w=620,color=BLUE):
  self.box(x,y,w,86+max(0,len(lines)-1)*26);self.dot(x+28,y+29,num,color);self.text(x+57,y+36,title,25,bold=True)
  for i,s in enumerate(lines):self.text(x+57,y+65+i*26,s,20,color=MUTED)
 def footer(self,s='Rev 2.1 • CAD view of the assembled board • Power off before changing wiring.'):
  self.text(40,self.h-24,s,18,color=MUTED)
 def save(self,name):
  (OUT/name).write_text(''.join(self.items)+'</svg>\n')
# Overview: the whole board with numbered landmarks.
f=Figure('Meet your DMC Lite Shield','Top view • Camera at upper left; DB37 at the bottom.',1100)
f.whole(25,125,635/W)
for x,y,n in [(95,88,1),(448,375,2),(1137,302,3),(598,760,4),(600,1362,5),(425,28,6)]: f.dot(25+x*635/W,125+y*807/H,n)
for y,n,t,ls in [(135,1,'Camera remote release',['J6 • Separate meter and shutter contacts.']), (250,2,'Four replaceable line drivers',['U1 / U2 / U3 / U4 • Two axes per IC.']), (365,3,'Controls and triggers',['J5 • 12 V input, logic, relay, switch, E-stop.']), (480,4,'Eight motor-signal ports',['CH1–4 in upper row; CH5–8 below.','RJ45 motion outputs — never Ethernet.']), (620,5,'DB37 motor-signal output',['Same eight axes, single-ended STEP/DIR.']), (735,6,'Status and activity lights',['Power, STEP activity and control inputs.'])]:f.card(725,y,n,t,ls)
f.box(40,950,1320,72);f.text(65,981,'The shield sends signals. External drivers and a separate supply power the motors.',24,bold=True);f.text(65,1009,'Click any illustration in the manual to open the full-size version.',20,color=MUTED)
f.footer();f.save('board-tour.svg')
# LEDs: physical locations checked against CAD component origins; badges offset from LED bodies.
f=Figure('Read the indicator lights','Numbered rings identify the LEDs; highlight colors are annotations, not simulated illumination.',1180)
f.whole(20,135,680/W)
leds=[('P',-13.484,2.434,'D11 · POWER','The shield has power.'),('E',35.8,4.6,'D1 · E-STOP INPUT','E-stop terminal is connected to GND.'),('S',11.12,.79,'D28 · SWITCH','Button is pressed.'),('R',25.945,-13.187,'D26 · RELAY','Relay coil is on.'),('L',28.186,-26.171,'D27 · LOGIC OUTPUT','Logic output is on.'),('1',-23.33,-52.668,'D3 · CH1 STEP',''),('2',-13.903,-52.758,'D18 · CH2 STEP',''),('3',3.995,-52.638,'D19 · CH3 STEP',''),('4',22.522,-52.328,'D20 · CH4 STEP',''),('5',-22.206,-77.002,'D21 · CH5 STEP',''),('6',-1.639,-76.982,'D22 · CH6 STEP',''),('7',16.459,-76.888,'D23 · CH7 STEP',''),('8',36.371,-76.728,'D24 · CH8 STEP','')]
for label,x,y,_,__ in leds:
 x,y=P(x,y);px=20+x*680/W;py=135+y*864/H
 f.line(px,py-12,px,py-27,'white',7);f.ring(px,py,12,TEAL if label.isdigit() else BLUE);f.line(px,py-12,px,py-27,TEAL if label.isdigit() else BLUE);f.dot(px,py-40,label,TEAL if label.isdigit() else BLUE,14)
for i,(n,x,y,t,d) in enumerate(leds[:5]): f.card(760,135+i*105,n,t,[d],590)
f.box(760,675,590,310);f.text(785,712,'1–8 · Blue STEP indicators',25,bold=True)
for i,(_,x,y,t,d) in enumerate(leds[5:]):f.text(785+(i%2)*285,754+(i//2)*40,t,22)
f.text(785,937,'Activity ≠ position or successful motion.',21,color=TEAL,bold=True);f.text(785,966,'Fast pulses may look continuously lit.',20,color=MUTED)
f.box(40,1020,1320,96,'#fff3df');f.text(65,1054,'Normally-closed E-stop: red may be ON in the normal state.',25,bold=True);f.text(65,1087,'The LED follows contact grounding. Confirm the firmware mode and actual stop behavior.',22)
f.footer();f.save('led-map.svg')
# Terminal crop. J5 is at R90: pin 9 is at the top, pin 1 is at the bottom.
f=Figure('J5: the nine screw terminals','Same view as the board tour. Pin 1 (+12V) is at the bottom, nearest to CH4.',850)
crop=(975,70,225,520);k=570/520;f.board(100,140,300,570,crop);left=100+(300-225*k)/2
rows=[(9,'GND','Common ground'),(8,'E-STOP','Stop contact to GND'),(7,'SWITCH','Normally open button to GND'),(6,'RLY OUT','Relay contact B'),(5,'RLY IN','Relay contact A'),(4,'LOGIC OUTPUT','5 V trigger signal (printed LOGIC 0)'),(3,'GND','Common ground'),(2,'GND','12 V supply negative'),(1,'+12V','12 V DC supply positive — input')]
for n,t,d in rows:
 x,y=P(36.55,-28.1+3.5*(n-1));x=left+(x-crop[0])*k;y=140+(y-crop[1])*k
 c=AMBER if n==1 else BLUE
 f.line(x+18,y,424,y,c);f.dot(442,y,n,c);f.text(478,y+9,t,25,c if n==1 else INK,bold=True);f.text(720,y+8,d,23)
f.box(40,728,1320,72,'#fff3df');f.text(65,758,'Pin 1 is a power input. Use regulated 12 V DC only. Never connect 24 V or a motor supply.',24,bold=True);f.text(65,787,'Do not put an external voltage on SWITCH or E-STOP. The relay contacts supply no voltage.',21)
f.footer();f.save('control-terminal.svg')
# Driver sockets and pin1.
f=Figure('Replace the right driver','TI AM26C31INE4 / AM26C31IN • 16-pin PDIP, package N • Socketed.',870)
crop=(50,178,800,390);scale=500/390;left=65+(1260-800*scale)/2
f.board(65,180,1260,500,crop)
for x,ref,chs in [(146,'U1','Channels 1 + 2'),(345,'U2','Channels 3 + 4'),(550,'U3','Channels 5 + 6'),(752,'U4','Channels 7 + 8')]:
 px=left+(x-crop[0])*scale;f.text(px,137,ref,30,bold=True,anchor='middle');f.text(px,167,chs,22,anchor='middle')
for x,y in [(86,236),(285,235),(490,237),(692,236)]:
 f.dot(left+(x-crop[0])*scale,180+(y-crop[1])*scale,'1',AMBER)
f.box(40,708,1320,95);f.text(65,744,'Pin 1 is at the upper-left contact of each socket in this view.',25,bold=True);f.text(65,778,'Align IC pin 1 with the PCB mark. Disconnect all power; fix the original fault before replacing.',22)
f.footer();f.save('driver-map.svg')
# RJ45 functional pin graphic, deliberately no invented mating view.
f=Figure('RJ45: one axis per connector','Signal assignments apply to every CH1–CH8 port. This is a pin table, not a mating-face drawing.',810)
f.board(35,145,430,450,(30,570,265,400))
labels=[('1','STEP+','Positive step'),('2','STEP−','Complementary step'),('3','DIR+','Positive direction'),('4','+5 V','Accessory supply'),('5','GND','Common'),('6','DIR−','Complementary direction'),('7','+5 V','Accessory supply'),('8','GND','Common')]
for i,(n,t,d) in enumerate(labels):
 y=160+i*62;f.box(520,y-25,825,54,'#edf3fc' if i%2==0 else '#f5f7fa');f.dot(550,y,n);f.text(590,y+8,t,25,bold=True);f.text(815,y+8,d,23)
f.text(65,625,'Twisted pairs: 1 + 2 and 3 + 6.',22,bold=True);f.text(65,657,'STEP− / DIR− are NOT ground.',22,color=AMBER,bold=True)
f.box(40,697,1320,65,'#fff3df');f.text(65,736,'Never connect to Ethernet / PoE. Accessory +5 V is not motor power; load budget unqualified.',22,bold=True)
f.footer();f.save('rj45-pinout.svg')
# DB37 bank mapping with real connector crop.
f=Figure('DB37: the same eight axes','Single-ended positive STEP/DIR outputs • Top view above; logical mapping below.',800)
f.board(80,115,1240,222,(40,1330,1120,215))
for i in range(8):
 x=45+i*165;f.box(x,385,150,170);f.text(x+75,424,f'CH{i+1}',27,bold=True,anchor='middle');f.text(x+75,470,f'STEP {i+2}',23,anchor='middle');f.text(x+75,510,f'DIR {i+21}',23,anchor='middle')
f.text(45,360,'Connector pin numbers — not physical pin positions',21,color=MUTED)
f.box(40,590,1320,115);f.text(65,627,'GND: 1, 18, 19 • +5 V accessory: 20, 37',26,bold=True);f.text(65,668,'Unconnected: 10–17 and 29–36. No negative STEP/DIR signals on DB37.',24)
f.footer('Use embossed pin numbers or a connector drawing; mating and solder views are mirrored.');f.save('db37-pinout.svg')
# Three wiring examples, drawn from the real terminals.
f=Figure('Three ways to connect J5','Power off before wiring. Do not connect anything here to pin 1 (+12V).',1000)
crop=(975,62,225,545);k=1.5;bx,by=40,130
f.board(bx,by,225*k,545*k,crop)
def J5(n):
 x,y=P(36.55,-28.1+3.5*(n-1));return bx+(x-crop[0])*k,by+(y-crop[1])*k
for y,h,title,pins,lines in [
 (150,258,'Button triggers Dragonframe',[(9,'GND'),(7,'SWITCH')],['Normally open pushbutton. Press connects SWITCH to GND.','Enable D49 in the M7 firmware. Assign Shoot in Scene → Triggers.']),
 (424,150,'Relay closes a contact input',[(6,'RLY OUT'),(5,'RLY IN')],['Connect to the two input terminals. No voltage supplied.','LOGIC_OUT_1. Low-voltage control only.']),
 (590,150,'Logic output triggers a 5 V input',[(4,'LOGIC OUTPUT'),(3,'GND')],['Pin 4 is the signal. Pin 3 is the common.','LOGIC_OUT_0. 5 V through 1 kΩ. No lamps or motors.'])]:
 f.box(660,y,700,h,'white',TEAL);c=y+h/2;f.text(685,c-28,title,27,bold=True)
 for i,t in enumerate(lines):f.text(685,c+10+i*32,t,21,color=MUTED)
 for n,t in pins:
  px,py=J5(n);f.line(px,py,660,py,width=5);f.dot(420,py,n);f.text(450,py-10,t,20,bold=True)
f.footer();f.save('trigger-wiring.svg')
# Stop state visual.
f=Figure('E-stop: match wiring and firmware','J5 pin 8 → stop contact → J5 GND (pin 9). The contact must not apply an external voltage.',1000)
crop=(975,70,225,120);k=1.9;f.board(40,125,225*k,120*k,crop)
f.box(800,160,560,150,'white',TEAL);f.text(825,215,'Stop contact',27,bold=True);f.text(825,255,'Voltage-free. Connects pin 8 to pin 9.',22,color=MUTED)
for n,t in [(9,'GND'),(8,'E-STOP')]:
 x,y=P(36.55,-28.1+3.5*(n-1));x=40+(x-crop[0])*k;y=125+(y-crop[1])*k
 f.line(x,y,800,y,width=5);f.dot(530,y,n);f.text(562,y-10,t,22,bold=True)
for x,title,states in [(40,'Normally open (NO)',[('Released','OPEN','No stop request'),('Pressed','CLOSED','Stop requested'),('Broken wire','OPEN','Not detected as a stop')]),(720,'Normally closed (NC)',[('Released','CLOSED','No stop request'),('Pressed','OPEN','Stop requested'),('Broken wire','OPEN','Stop requested')])]:
 f.box(x,400,640,405);f.text(x+25,445,title,29,bold=True)
 for i,(a,b,c) in enumerate(states):
  y=505+i*95;f.text(x+25,y,a,24,bold=True);f.text(x+270,y,b,24,color=TEAL,bold=True);f.text(x+25,y+34,c,23)
f.box(40,835,1320,85,'#fff3df');f.text(65,868,'Enable D48 in the firmware. For NC, also enable the normally-closed setting.',24,bold=True);f.text(65,901,'Red LED = grounded input. This input requests a firmware stop; it does not cut motor power.',22)
f.footer('Test released, pressed and disconnected states before motion. This is not a safety-rated stop circuit.');f.save('estop-states.svg')
# Firmware visual workflow, not a fake UI screenshot.
f=Figure('Flash BOTH Arduino cores','Use the matching dmc_m7 and dmc_m4 folders supplied with your Dragonframe installation.',790)
f.box(40,140,1320,120);f.text(65,181,'Find the sketches',28,bold=True);f.text(65,222,'Dragonframe installation → Resources → Arc Motion Control → dmc',27)
f.card(40,295,'1','Main core: M7',['Open dmc_m7/dmc_m7.ino','Target core: Main core','Flash split: 1.5MB M7 + 0.5MB M4','Click Upload; wait for success.'],640)
f.card(720,295,'2','Co-processor: M4',['Open dmc_m4/dmc_m4.ino','Target core: M4 Co-processor','Same flash split as M7','Click Upload; wait for success.'],640)
f.box(40,520,1320,150);f.text(65,561,'Then connect Dragonframe',28,bold=True);f.text(65,603,'Scene → Connections → Add Connection → dmc-lite',27);f.text(65,640,'Select an ArcMoco slot and the GIGA USB port. Connect and test one axis.',23)
f.footer('Instruction diagram, not an IDE screenshot • Verify compiles only; Upload writes the firmware.');f.save('flashing-workflow.svg')
# System signal/power view.
f=Figure('How the system connects','The shield controls external drivers. It does not drive motor windings.',680)
f.box(440,115,360,280);f.image(ISO,470,120,300,300*ISO.height/ISO.width);f.text(620,383,'Shield on Arduino GIGA',24,bold=True,anchor='middle')
for x,w,t,sub in [(40,280,'Computer','Dragonframe'),(930,420,'External motor driver','One per axis')]:
 f.box(x,175,w,150);f.text(x+w/2,230,t,27,bold=True,anchor='middle');f.text(x+w/2,276,sub,24,anchor='middle')
f.line(320,250,440,250);f.text(345,220,'USB',22)
f.line(800,250,930,250);f.text(811,210,'STEP / DIR',19)
f.box(930,435,420,120,'#e6f5f0');f.text(1140,478,'Motor',29,bold=True,anchor='middle');f.text(1140,518,'Driver supplies winding current',21,anchor='middle');f.line(1140,325,1140,435,TEAL);f.text(1160,386,'Motor cable',20)
f.box(40,435,760,120,'#fff3df');f.text(65,479,'Separate motor power supply',27,bold=True);f.text(65,520,'Connect to the external driver, per its manual.',23);f.line(800,495,865,495,AMBER);f.line(865,495,865,300,AMBER);f.line(865,300,930,300,AMBER)
f.footer('Conceptual system diagram • Check receiver input requirements before connecting RJ45 or DB37.');f.save('system-connections.svg')
# Camera: do not invent TRS assignment.
f=Figure('Camera: meter and shutter contacts','J6 is a remote-release interface, separate from camera USB/live view.',650)
f.board(30,145,570,330,(-40,0,320,185))
f.card(680,145,'T','Tip — shutter',['J6 pad 2 → contact to common'],670)
f.card(680,245,'R','Ring — meter / focus',['J6 pad 3 → contact to common'],670)
f.card(680,345,'S','Sleeve — camera common',['J6 pad 1 • Isolated from shield GND'],670)
f.box(40,510,1320,75,'#fff3df');f.text(65,542,'Camera plugs are different. Compare your cable with your camera manual.',25,bold=True);f.text(65,572,'The same T / R / S legend is printed on the underside of the board.',21)
f.footer();f.save('camera-contacts.svg')
# Large-component focus plates: retain source pixels, wash out only the context.
# Coordinates are figure units.
focuses = [
 ('focus-rj45.svg', 'Eight RJ45 motor ports', 'CH1–4 above • CH5–8 below',
  [(x,580,250,338) for x in (38,328,619,909)]+[(x,963,250,338) for x in (42,332,623,913)],
  'STEP / DIR signals to external drivers. Not Ethernet.'),
 ('focus-db37.svg', 'DB37 motor output', 'Same eight channels • Single-ended signals',
  [(50,1338,1102,208)], 'Alternative motor-signal connection; not extra axes.'),
 ('focus-drivers.svg', 'Four replaceable driver ICs', 'U1 · U2 · U3 · U4',
  [(x,211,164,330) for x in (64,263,468,670)],
  'Two axes per IC • AM26C31IN / AM26C31INE4, PDIP-16.'),
 ('focus-terminal.svg', 'Nine screw terminals', 'J5 • Power, controls and triggers',
  [(1068,74,128,510)], '12 V input, logic output, relay, switch, E-stop and GND.'),
]
for name,title,sub,regions,note in focuses:
 parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="700" height="1070" viewBox="0 0 700 1070" role="img"><title>{escape(title)}</title><desc>{escape(sub)}. The rest of the board is faded.</desc><rect width="700" height="1070" fill="white"/>',
  f'<text x="30" y="48" font-family="Arial,Helvetica,sans-serif" font-size="29" font-weight="700" fill="{INK}">{escape(title)}</text>',
  f'<text x="30" y="82" font-family="Arial,Helvetica,sans-serif" font-size="21" fill="{MUTED}">{escape(sub)}</text>',
  '<svg x="25" y="115" width="650" height="826" viewBox="-30 -5 1240 1555">',
  '<defs><mask id="context-wash"><rect x="-40" y="-20" width="1280" height="1600" fill="white"/>']
 for x,y,w,h in regions:
  parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="black"/>')
 parts += ['</mask></defs>',f'<image x="-40" y="-20" width="1280" height="1600" href="{data(TOP,1700)}"/>',
  '<rect x="-40" y="-20" width="1280" height="1600" fill="white" opacity="0.55" mask="url(#context-wash)"/>']
 for x,y,w,h in regions:
  parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="none" stroke="{BLUE}" stroke-width="5"/>')
 parts += ['</svg>',f'<text x="30" y="985" font-family="Arial,Helvetica,sans-serif" font-size="21" fill="{INK}">{escape(note)}</text>',
  f'<text x="30" y="1037" font-family="Arial,Helvetica,sans-serif" font-size="17" fill="{MUTED}">Rev 2.1 • CAD view of the assembled board.</text></svg>']
 (OUT/name).write_text(''.join(parts)+'\n')
print('Built 15 SVG figures.')

# Mobile viewport crops keep the same source coordinates and annotations.
import re
mobile_regions = {
 'board-tour': [(2,113,680,832)],
 'led-map': [(180,98,525,140),(470,250,225,230),(20,480,685,220),(20,700,685,240)],
 'control-terminal': [(100,135,610,580)],
 'driver-map': [(170,110,522,575),(692,110,522,575)],
 'rj45-pinout': [(25,140,460,455)],
 'db37-pinout': [(75,112,1250,228)],
 'camera-contacts': [(25,140,580,340)],
}
for name, boxes in mobile_regions.items():
    original = (OUT / (name + '.svg')).read_text()
    for i, (x,y,w,h) in enumerate(boxes):
        cropped = re.sub(r'<svg\b[^>]*>', f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{x} {y} {w} {h}" role="img">', original, count=1)
        (OUT / f'{name}-detail-{i+1}.svg').write_text(cropped)
