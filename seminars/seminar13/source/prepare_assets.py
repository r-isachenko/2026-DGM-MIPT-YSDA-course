"""Reuse selected exhibits from the twelve seminars without changing their pixels."""
from pathlib import Path
import base64,json,re,shutil,hashlib
ROOT=Path(__file__).resolve().parents[1]; COURSE=ROOT.parents[1]
SELECTION={
 'sdxl':('seminar9/seminar9.ipynb',24,5),
 'refiner':('seminar9/seminar9.ipynb',25,1),
 'cross':('seminar9/seminar9.ipynb',8,0),
 'pixel_mask':('seminar1/seminar1_Part2_PixelCNN.ipynb',16,0),
 'var':('seminar1/seminar1_Part3_VAR.ipynb',7,0),
 'flow':('seminar2/seminar2.ipynb',3,0),
 'coupling':('seminar2/seminar2_real_nvp.ipynb',11,0),
 'gmm':('seminar3/seminar_3.ipynb',45,0),
 'elbo':('seminar3/seminar_3.ipynb',35,0),
 'vae':('seminar3/seminar3_vae.ipynb',3,0),
 'collapse':('seminar3/seminar3_vae.ipynb',69,0),
 'gan':('seminar4/seminar4_wgan.ipynb',5,0),
 'gan_gradients':('seminar4/seminar4_wgan.ipynb',8,0),
 'style':('seminar5/seminar5_stylegan.ipynb',5,0),
 'truncation':('seminar5/seminar5_stylegan.ipynb',7,0),
 'portraits':('seminar5/seminar5_stylegan.ipynb',98,0),
 'score':('seminar6/ncsn.ipynb',10,0),
 'noise_scales':('seminar6/ncsn.ipynb',19,0),
 'ncsn':('seminar6/ncsn.ipynb',25,0),
 'ddpm_forward':('seminar7/seminar7.ipynb',24,0),
 'denoise_prediction':('seminar7/seminar7_ddpm_mnist.ipynb',15,0),
 'ddim':('seminar7/seminar7_ddpm_mnist.ipynb',22,0),
 'guidance':('seminar8/seminar8.ipynb',9,1),
 'clip':('seminar8/seminar8.ipynb',11,0),
 'glide':('seminar8/seminar8.ipynb',17,0),
 'dalle':('seminar8/seminar8.ipynb',20,0),
 'imagen':('seminar8/seminar8.ipynb',25,0),
}
FILES={
 'ldm':'seminar10/assets/ldm-original.png',
 'lora':'seminar10/assets/lora-paper.png',
 'dreambooth':'seminar10/assets/dreambooth-system.png',
 'blora':'seminar10/assets/blora-paper-method.png',
 'zip':'seminar10/assets/zip-columns-detail.png',
 'control':'seminar10/assets/control-block.png',
 'control_maps':'seminar10/assets/control-maps.jpg',
 'ip':'seminar10/assets/ip-attention-detail.png',
 'lightning':'seminar11/assets/detail_lightning_mse.png',
 'lcm':'seminar11/assets/consistency.png',
 'turbo':'seminar11/assets/add_trim.png',
 'flux_streams':'seminar11/assets/detail_joint_streams.png',
 'flux_mod':'seminar11/assets/detail_flux_modulation_compact.png',
 'rope':'seminar11/assets/detail_rope.png',
 'kontext':'seminar11/assets/kontext.jpg',
 'edit0':'seminar11/assets/edit0.jpg','edit1':'seminar11/assets/edit1.jpg','edit2':'seminar11/assets/edit2.jpg',
 'nano':'seminar11/assets/nano_edit.png',
 'video_vae':'seminar12/assets/papers/wan_vae.png',
 'video_attention':'seminar12/assets/attention_masks.png',
 'i2v':'seminar12/assets/papers/wan_i2v.png',
 'causvid':'seminar12/assets/papers/causvid_method.png',
 'stream':'seminar12/assets/diagrams/stream_timeline.png',
}
manifest=[]
for name,(path,i,j) in SELECTION.items():
 p=COURSE/'seminars'/path;nb=json.loads(p.read_text());c=nb['cells'][i];s=''.join(c['source']);ims=[]
 for m in re.finditer(r'data:image/(png|jpeg|jpg|gif);base64,([A-Za-z0-9+/=\s]+)',s):ims.append((m[1],base64.b64decode(m[2])))
 for n,mimes in c.get('attachments',{}).items():
  for mime,v in mimes.items():
   if mime.startswith('image/') and mime!='image/svg+xml':ims.append((mime.split('/')[1],base64.b64decode(''.join(v))))
 for o in c.get('outputs',[]):
  for mime,v in o.get('data',{}).items():
   if mime in ['image/png','image/jpeg','image/gif']:ims.append((mime.split('/')[1],base64.b64decode(''.join(v))))
 ext,b=ims[j];ext='jpg' if ext=='jpeg' else ext
 dst=ROOT/'assets'/f'{name}.{ext}';dst.write_bytes(b)
 manifest.append(dict(file=dst.name,source=str(p.relative_to(COURSE)),cell_zero_based=i,image_index=j,sha256=hashlib.sha256(b).hexdigest()))
for name,path in FILES.items():
 p=COURSE/'seminars'/path;dst=ROOT/'assets'/(name+p.suffix);shutil.copyfile(p,dst)
 manifest.append(dict(file=dst.name,source=str(p.relative_to(COURSE)),sha256=hashlib.sha256(dst.read_bytes()).hexdigest()))
(ROOT/'assets/sources.json').write_text(json.dumps(manifest,indent=2))
print('Prepared',len(manifest),'source exhibits')
