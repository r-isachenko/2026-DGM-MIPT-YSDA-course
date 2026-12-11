"""Editable teaching schematics and analytic plots; not model benchmarks."""
from pathlib import Path
import json,html,textwrap
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]; A=ROOT/'assets'
slides=json.loads((ROOT/'source/slides.json').read_text())['slides']
for i,s in enumerate(slides,1):
 if not s.get('diagram'):continue
 nodes=s['diagram'];n=len(nodes);h=450;gap=27;bh=(h-24-gap*(n-1))/n
 out=['<svg xmlns="http://www.w3.org/2000/svg" width="650" height="450" viewBox="0 0 650 450" role="img">',f'<title>{html.escape(s["title"])}</title>','<defs><marker id="arrow" markerWidth="10" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0 0L8 4L0 8" fill="none" stroke="#5d8195" stroke-width="1.5"/></marker></defs>','<rect width="650" height="450" fill="white"/>']
 for j,(title,body) in enumerate(nodes):
  y=12+j*(bh+gap);color=['#eaf3f8','#eaf5ef','#fdf4e6','#f0eff9'][j%4]
  out.append(f'<rect x="16" y="{y}" width="618" height="{bh}" rx="12" fill="{color}"/>')
  out.append(f'<text x="43" y="{y+bh/2-8}" font-family="Arial,sans-serif" font-size="27" font-weight="bold" fill="#193e51">{html.escape(title)}</text>')
  out.append(f'<text x="43" y="{y+bh/2+24}" font-family="Arial,sans-serif" font-size="23" fill="#426375">{html.escape(body)}</text>')
  if j<n-1:out.append(f'<path d="M325 {y+bh+3}V{y+bh+gap-5}" stroke="#5d8195" stroke-width="2" marker-end="url(#arrow)"/>')
 out.append('</svg>');(A/s['figure']).write_text(''.join(out))
plt.rcParams.update({'font.size':15,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#284e63','text.color':'#284e63','axes.edgecolor':'#9aabb3','svg.fonttype':'none','svg.hashsalt':'seminar13','savefig.facecolor':'white'})
def save(fig,name):
 fig.tight_layout(pad=1.5);p=A/(name+'.svg');fig.savefig(p,metadata={'Date':None});plt.close(fig)
 p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
x=np.linspace(-6,6,800);normal=lambda x,m,s:np.exp(-.5*((x-m)/s)**2)/(np.sqrt(2*np.pi)*s)
p=.5*normal(x,-2,.65)+.5*normal(x,2,.65)
fig,axs=plt.subplots(2,1,figsize=(7,5.4),sharex=True)
for ax,m,s,title in [(axs[0],0,np.sqrt(4+.65**2),'Cover both modes'),(axs[1],2,.65,'Concentrate near one mode')]:
 ax.plot(x,p,color='#243c4b',lw=2,label='Target p');ax.plot(x,normal(x,m,s),color='#227aa3',lw=3,label='Candidate q');ax.set_title(title,loc='left',fontsize=17);ax.set_ylabel('Density');ax.legend(frameon=False,fontsize=12,loc='upper right')
axs[1].set_xlabel('x · schematic candidates, not an optimization run');save(fig,'kl')
h=.05;k=np.arange(101);v0=4;det=v0*(1-h)**(2*k);ula=det+2*h*(1-(1-h)**(2*k))/(1-(1-h)**2)
fig,ax=plt.subplots(figsize=(7,5));ax.plot(k,det,label='Gradient only',lw=3,color='#bd7a32');ax.plot(k,ula,label='Langevin · h = 0.05',lw=3,color='#227aa3');ax.axhline(1,ls='--',color='#547762',label='Target variance = 1');ax.set(xlabel='Iteration',ylabel='Variance of samples',ylim=(0,4.2));ax.legend(frameon=False);save(fig,'langevin')
t=np.linspace(0,2,200);grid=np.linspace(0,2,5);dt=.5;eu=[1.];he=[1.]
for _ in range(4):eu.append(eu[-1]*(1-dt));he.append(he[-1]*(1-dt+dt*dt/2))
fig,ax=plt.subplots(figsize=(7,5));ax.plot(t,np.exp(-t),label='Exact: dx/dt = −x',color='#243c4b',lw=2);ax.plot(grid,eu,'o-',label='Euler · 1 call/step',color='#bd7a32',lw=2);ax.plot(grid,he,'o-',label='Heun · 2 calls/step',color='#227aa3',lw=2);ax.set(xlabel='Time',ylabel='State x');ax.legend(frameon=False);save(fig,'solver')
print('Created',sum(bool(s.get('diagram')) for s in slides),'editable diagrams and 3 analytic plots')
